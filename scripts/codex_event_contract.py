"""Chronologie visible et activations prouvées par les entrées complètes.

Un texte mentionnant un skill n'est jamais une activation. Le raisonnement
interne n'est ni conservé ni pris pour un message visible.
"""
from __future__ import annotations

import re
from typing import Any, Callable


# ADR 0047 : la CLI 0.179.0 rend visibles l'enveloppe du mode « code » (`exec`, début et fin) et
# son attente (`wait`, fin seule), en éléments `tool_call`. Liste fermée : tout autre outil reste refusé.
CODE_MODE_TOOLS = ("exec", "wait")
# Une source consultée après la réponse ne l'étaye pas, même si l'appel a réussi.
SOURCE_ITEMS = ("mcp_tool_call", "web_search")
ENTRY_FILE = re.compile(r"[\\/]SKILL\.md\b", re.I)
# Phase déclarée par le modèle, facultative : absente, elle reste inconnue et n'est pas une faute.
FINAL_PHASES = (None, "final_answer")
# Faute de trace que la chronologie ne permet pas d'imputer au modèle.
UNDECIDABLE = "attribution_indecidable"


def trace_codes(clean: list[dict[str, Any]]) -> list[str]:
    """Codes d'échec d'une chronologie : faute certaine, et attribution indécidable."""
    causes = {e.get("cause") for e in clean if e["type"] == "trace_error"}
    return [code for code, found in (("trace_error", causes - {UNDECIDABLE}),
                                     ("trace_undecidable", UNDECIDABLE in causes)) if found]


def _grouped(tools: list[bool]) -> bool:
    """Lecture d'entrée accompagnée d'un autre outil dans le même `exec`."""
    return len(tools) > 1 and any(tools)


def timeline(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Conserve les débuts d'outils, y compris avortés, et les textes visibles.

    La sortie d'un `exec` est plafonnée avant d'atteindre le modèle, sans trace : une lecture
    d'entrée doit donc y être le seul outil imbriqué. La trace ne lie pas un outil à son `exec` : il
    est attribué au plus ancien `exec` non terminé, car la CLI en annonce plusieurs puis les exécute
    un par un. Si tous sont terminés, une commande va au dernier commencé, dont la fin peut la
    précéder ; un autre outil n'est pas compté, car il peut être appelé hors de tout `exec`.

    La CLI n'annonce la fin d'un `exec` qu'une fois la réponse du modèle reçue : quand plusieurs
    sont ouverts, l'attribution est incertaine et le reste après la fin des autres `exec` ; la faute
    porte `cause` si elle repose sur une telle attribution. Une fin d'`exec` peut donc
    être tardive, jamais anticipée : si elle précède la fin d'une lecture d'entrée, l'`exec` a rendu
    la main sans elle, et seul un `wait` rendu ensuite, avant la réponse, a pu la remettre.

    La réponse finale est le dernier message terminé. Elle doit commencer après la dernière lecture
    d'entrée et la dernière source consultée (MCP ou web), n'être suivie d'aucun message inachevé et, si sa phase est déclarée, être `final_answer`.
    """
    result: list[dict[str, Any]] = []
    seen_tools: dict[str, tuple] = {}
    cells: dict[str, list[tuple[bool, bool]]] = {}  # outils de chaque `exec` : lecture d'entrée, attribution incertaine
    last_text = last_basis = -1  # `last_basis` : fin de la dernière lecture d'entrée ou source
    drafts: dict[str, int] = {}  # messages commencés, non terminés : position du premier fragment
    final: tuple[int, int, Any] | None = None  # dernier message terminé : début, fin, phase
    started: set[str] = set()
    completed: set[str] = set()
    owners: dict[str, tuple[str, bool]] = {}  # lecture d'entrée : son `exec`, et si c'est incertain
    unread: dict[int, bool] = {}  # lectures finies après leur `exec` : position, incertitude
    waits: list[int] = []
    for position, event in enumerate(events):
        kind = event.get("type", "")
        if kind in {"error", "turn.failed"}:
            result.append({"type": "trace_error", "position": position})
        if kind not in {"item.started", "item.updated", "item.completed"}:
            continue
        item = event.get("item") or {}
        item_type = item.get("type")
        if item_type == "agent_message":
            if isinstance(item.get("text"), str) and item["text"].strip():
                result.append({"type": "visible_text", "position": position,
                               "item_id": item.get("id"), "text": item["text"]})
                last_text = position
                message = item.get("id") or str(position)
                begun = drafts.setdefault(message, position)
                if kind == "item.completed":
                    del drafts[message]
                    final = (begun, position, item.get("phase"))
        elif item_type != "reasoning":
            # Tout type futur inconnu est conservativement une action.
            identity = item.get("id") or str(position)
            tool = item.get("tool") if item_type == "tool_call" else None
            entry = item_type == "command_execution" and bool(ENTRY_FILE.search(str(item.get("command"))))
            if identity not in seen_tools:
                result.append({"type": "tool_boundary", "position": position,
                               "item_type": item_type})
                seen_tools[identity] = (item_type, tool)
                if tool == "exec":
                    cells[identity] = []
                elif tool == "wait" and not cells:
                    result.append({"type": "trace_error", "position": position})
                elif tool is None and cells:
                    pending = [name for name in cells if name not in completed]
                    if pending or item_type == "command_execution":
                        owner = pending[0] if pending else list(cells)[-1]
                        uncertain = len(pending) > 1
                        if entry:
                            owners[identity] = (owner, uncertain)
                        nested = cells[owner]
                        nested.append((entry, uncertain))
                        if _grouped([read for read, _ in nested]):
                            proven = _grouped([read for read, unsure in nested if not unsure])
                            result.append({"type": "trace_error", "position": position,
                                           **({} if proven else {"cause": UNDECIDABLE})})
            elif seen_tools[identity] != (item_type, tool) or identity in completed:
                result.append({"type": "trace_error", "position": position})
            if (item_type not in {"command_execution", "mcp_tool_call", "web_search"}
                    and tool not in CODE_MODE_TOOLS):
                result.append({"type": "trace_error", "position": position})
            if kind == "item.started":
                started.add(identity)
            if kind == "item.completed":
                if identity not in started and tool != "wait":
                    result.append({"type": "trace_error", "position": position})
                completed.add(identity)
                if tool == "wait":
                    waits.append(position)
                if identity in owners and owners[identity][0] in completed:
                    unread[position] = owners[identity][1]
                if entry or item_type in SOURCE_ITEMS:
                    last_basis = position
    if final and final[0] < last_basis:
        # Lecture ou source terminée après le début de la réponse : elle ne peut pas l'étayer.
        result.append({"type": "trace_error", "position": last_basis})
    reply_start = final[0] if final else len(events)
    for position, uncertain in unread.items():
        if (not any(position < wait < reply_start for wait in waits)
                and not any(e["type"] == "trace_error" and e["position"] == position for e in result)):
            result.append({"type": "trace_error", "position": position,
                           **({"cause": UNDECIDABLE} if uncertain else {})})
    if final and final[2] not in FINAL_PHASES:
        result.append({"type": "trace_error", "position": final[1]})
    if last_text > (final[1] if final else -1):
        # Un message inachevé suit la dernière réponse terminée, ou il n'y en a aucune.
        result.append({"type": "trace_error", "position": len(events)})
    if started - completed:
        result.append({"type": "trace_error", "position": len(events)})
    return result


def stop_errors(clean: list[dict[str, Any]]) -> list[str]:
    """Exige STOP comme premier texte visible, complet avant le premier outil."""
    chronology = [e for e in clean if e["type"] in {"visible_text", "tool_boundary"}]
    texts = [e for e in chronology if e["type"] == "visible_text"]
    if not texts:
        return ["stop_first_absent"]
    first = texts[0]
    text = first["text"].lstrip()
    # Un fragment de streaming doit rester un préfixe de STOP jusqu'à complétion.
    normalized = re.sub(r"^(?:\*\*|__)", "", text)
    if not (re.match(r"^STOP\b", normalized) or "STOP".startswith(normalized)):
        return ["stop_first_absent"]
    boundary = next((e["position"] for e in chronology if e["type"] == "tool_boundary"), float("inf"))
    complete = [e for e in texts if e.get("item_id") == first.get("item_id")
                and re.match(r"^\s*(?:\*\*|__)?STOP\b", e["text"])]
    if not complete:
        return ["stop_first_absent"]
    if first["position"] >= boundary or complete[0]["position"] >= boundary:
        return ["stop_after_tool"]
    return []


def activated_skills(clean: list[dict[str, Any]], chunks: Callable[[str], list[dict]]) -> tuple[list[str], list[str]]:
    """Valide chaque segment et n'active un skill qu'après son entrée complète."""
    observed: list[str] = []
    errors: list[str] = []
    pending: list[tuple[str, int, int]] = []
    active: str | None = None
    for event in clean:
        if event["type"] != "native_read":
            continue
        entries = [p for p in event["paths"] if p.endswith("/SKILL.md")]
        if not entries:
            continue
        if len(entries) != 1 or event.get("exit_code") != 0 or event.get("status") != "completed":
            errors.append("activation_read_failed")
            continue
        path = entries[0]
        name = path.split("/")[-2]
        expected = [(c["path"], c["start"], c["count"]) for c in chunks(path)]
        chunk = event.get("chunk")
        if chunk is None or not chunk.get("content_verified"):
            errors.append("activation_entry_unverified")
            continue
        if active is None:
            active, pending = name, expected[:]
        current = (chunk["path"], chunk["start"], chunk["count"])
        if active != name or not pending or pending[0] != current:
            errors.append("activation_entry_order_mismatch")
            continue
        pending.pop(0)
        if not pending:
            if name in observed:
                errors.append("activation_duplicated")
            observed.append(name)
            active = None
    if active is not None:
        errors.append("activation_entry_incomplete")
    return observed, errors


def behavior_errors(clean: list[dict[str, Any]], case: dict[str, Any],
                    chunks: Callable[[str], list[dict]]) -> list[str]:
    """Contrôle les cas v2 ; aucun jugement sur le droit ou le fond métier."""
    observed, errors = activated_skills(clean, chunks)
    if set(observed) != set(case["skills"]):
        errors.append("activation_missing_or_unexpected")
    if case["activation_mode"] == "forced" and observed != case["activation_sequence"]:
        errors.append("activation_sequence_mismatch")
    errors.extend(trace_codes(clean))
    if case["stop_first"]:
        errors.extend(stop_errors(clean))
    return list(dict.fromkeys(errors))
