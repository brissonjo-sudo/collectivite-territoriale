"""Assemble exclusivement des pièces réelles liées ; ne fabrique aucun avis humain.

La sortie est un dossier de distribution indépendant du checkout candidat.
L'intégration de ses pièces dans le dépôt reste une décision séparée.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import shutil
from typing import Any

import run_codex_campaign as campaign
from codex_event_contract import activated_skills, stop_errors
from measurement_common import (CONFIGURATION, binding, bound, candidate, canonical, checked,
                                digest, fingerprint, output_outside, seal, write_new)
from qualify_distribution import distribution_errors, _distribution_errors
from public_projection import publish
from dcp_reference import reference, copy_reference
from review_codex_campaign import validate_report
from human_resolution import load_bundle
from cli_toolchains import (contract_file, measurement_contract, measurement_model, prove_toolchains,
                            require_cycle_version, toolchains)

ROOT = Path(__file__).resolve().parents[1]


def measurement_cases(root: Path, commit: str) -> dict[str, dict]:
    """Sélection fermée pour les entrées directes de l'assembleur, sans champ de preuve."""
    contract = measurement_contract(root, commit)
    version = json.loads((root / '.codex-plugin/plugin.json').read_bytes())['version']
    require_cycle_version(contract, version, commit)
    cases = (campaign.load_cycle_cases(root, contract_file(contract)) if contract is not None
             else json.loads((root / 'tests/cas-plugin.json').read_bytes()))
    return {c['id']: c for c in cases}


def qualified_run(case: dict, proof: dict, commit: str, relative: str,
                  resolution: dict | None, measurement_commit: str) -> dict:
    """Projection de sortie ; conserve verdict/réserve humains et statut automatique source."""
    activated = activated_skills(proof['events'], campaign.entry_chunks)[0] if case.get('schema_version') == 2 else case['activation_sequence']
    tools = ['mcp__droit-francais__' + e['tool'] for e in proof['events'] if e['type'] == 'mcp_call' and e['succeeded']]
    return {'case_id': case['id'], 'plugin_commit': commit, 'evidence_path': relative,
        'technical_status': 'passed', 'status': 'passed' if resolution else 'blocked', 'activated_skills': activated,
        'invariants': resolution['invariants'] if resolution else {i: False for i in case['invariants']},
        'human_invariants_reviewed': bool(resolution),
        'human_verdict': resolution['human_verdict'] if resolution else None,
        'human_reservation': resolution['reservation'] if resolution else None,
        'human_resolutions': resolution['resolutions'] if resolution else [],
        'measurement_commit': measurement_commit, 'mcp_tools': tools,
        'mcp_status': 'disabled' if case['mcp_mode'] == 'disabled' else 'passed'}


def human_review_fields(linked: dict, source_index: dict) -> dict:
    """Lit la décision globale existante sans supprimer ses réserves ni muter l'avis source."""
    value = copy.deepcopy(linked['human'])
    value['linked_sources'] = source_index
    return value


def campaign_inputs(root: Path, commit: str, directory: Path, baseline: dict) -> tuple[dict, dict[str, tuple[Path, dict]]]:
    """Recalcule les contrôles des dix-huit cas, pas seulement leurs statuts."""
    summary_path = directory / "summary.json"
    untrusted = json.loads(summary_path.read_bytes())
    # V2 et v3 conservent exactement les dix-huit identifiants historiques.
    # Couverture et origine réelle restent contrôlées avant le choix du contrat.
    expected_ids = {c['id'] for c in json.loads((root / 'tests/cas-plugin.json').read_bytes())}
    runs = untrusted.get("runs", [])
    if len(runs) != len(expected_ids) or {r.get("case_id") for r in runs} != expected_ids:
        raise ValueError("Un run manque, est ajouté ou dupliqué")
    summary = checked(summary_path, commit, {"real_campaign"})
    cases = measurement_cases(root, commit)
    # measurement_cases a déjà lié cette version au commit ; le modèle en découle (ADR 0047).
    model = measurement_model(json.loads((root / '.codex-plugin/plugin.json').read_bytes())['version'])
    if any(summary.get(k) != v for k, v in baseline.items()):
        raise ValueError("Baseline de campagne divergente")
    loaded = {}
    for run in runs:
        path = bound(directory, {"evidence_path": run["evidence_path"], "sha256": run["evidence_sha256"]})
        proof = checked(path, commit, {"real_cli"})
        case = cases[run["case_id"]]
        if any(proof.get(k) != v for k, v in baseline.items()):
            raise ValueError("Runtime ou outillage du run divergent")
        if proof.get("events_sha256") != digest(canonical(proof["events"])):
            raise ValueError("Événements altérés")
        if proof["case_sha256"] != digest(json.dumps(case, sort_keys=True, ensure_ascii=False).encode()):
            raise ValueError("Cas de mesure divergent")
        if (proof.get("model_requested") != model
                or proof["origin"]["prompt_sha256"] != digest(campaign.prompt(case).encode())):
            raise ValueError("Modèle ou entrée de campagne divergent")
        if proof["runner_sha256"] != fingerprint(root / "scripts/run_codex_campaign.py"):
            raise ValueError("Lanceur de mesure divergent")
        if (campaign.failures(proof["events"], case, proof["process_exit"], proof["profile"])
                or proof["technical_status"] != "passed" or proof["failures"]
                or run["technical_status"] != "passed" or run["failures"]):
            raise ValueError("Run technique en échec")
        loaded[run["case_id"]] = (path, proof)
    if len({p[1]["origin"]["thread_id"] for p in loaded.values()}) != len(loaded):
        raise ValueError("Conversation réutilisée entre cas")
    if summary["technical_passed_count"] != len(cases) or summary["case_count"] != len(cases):
        raise ValueError("Nombre de réussites de campagne divergent")
    return summary, loaded


def dcp_input(root: Path, path: Path | None) -> dict:
    """DCP-0 : mesure du skill autonome, jamais du runtime plugin."""
    return reference(root, path)


def assemble(root: Path, commit: str, campaign_dir: Path, smoke_path: Path,
             dcp_path: Path | None, review_dir: Path, output: Path,
             human_bundle: Path | None = None) -> Path:
    """N'écrit la preuve release qu'après validation et qualification en staging."""
    if dcp_path is None or not dcp_path.is_file():
        raise ValueError("Mesure DCP absente")
    baseline = candidate(root, commit)
    linked = load_bundle(root, human_bundle, baseline) if human_bundle is not None else None
    if linked:
        campaign_data, runs = linked['campaign'], linked['runs']
    else:
        campaign_data, runs = campaign_inputs(root, commit, campaign_dir, baseline)
    cases = linked['cases'] if linked else measurement_cases(root, commit)
    upstream = json.loads((root / "upstream.json").read_bytes())["skills"]
    dcp = dcp_input(root, dcp_path)
    smoke = checked(smoke_path, commit, {"real_smoke"}, 'smoke_cli')
    if any(smoke.get(k) != v for k, v in baseline.items()) or smoke.get("credentials_copied") is not False or smoke.get("user_config_unchanged") is not True:
        raise ValueError("Smoke d'un autre runtime ou configuration utilisateur affectée")
    smoke_runs = smoke.get("runs", [])
    if len(smoke_runs) != 2 or {r["case_id"] for r in smoke_runs} != {"activation-implicite", "mcp-installe"}:
        raise ValueError("Smoke incomplet")
    smoke_receipts = []
    for item in smoke_runs:
        proof = checked(bound(smoke_path.parent, item["proof"]), commit, {"real_cli"}, 'smoke_cli')
        smoke_receipts.append(proof['origin'])
        if (proof["process_exit"] != 0 or proof["candidate_entry_read"] is not True
                or proof["installed_mcp_success"] is not True or proof["technical_status"] != "passed"):
            raise ValueError("Smoke en échec")
        if item["case_id"] == "activation-implicite" and (proof["stop_first"] is not True or stop_errors(proof["chronology"])):
            raise ValueError("STOP du smoke non prouvé")
    if linked:
        review, reviews = linked['review'], linked['reviews']
    else:
        review, reviews = checked(review_dir / "summary.json", commit, {"real_review"}), {}
    if any(review.get(k) != v for k, v in baseline.items()):
        raise ValueError("Baseline de relecture divergente")
    if not linked and (len(review["runs"]) != len(cases) or {r["case_id"] for r in review["runs"]} != set(cases)):
        raise ValueError("Relecture incomplète")
    for item in ([] if linked else review["runs"]):
        path = bound(review_dir, {"evidence_path": item["evidence_path"], "sha256": item["evidence_sha256"]})
        proof = checked(path, commit, {"real_cli"})
        validate_report(proof["report"], cases[item["case_id"]]["invariants"])
        replies = [e["text"] for e in runs[item["case_id"]][1]["events"] if e["type"] == "reply"]
        if not replies or proof.get("reply_sha256") != digest(replies[-1].encode()):
            raise ValueError("Relecture liée à un autre texte de réponse")
        if proof["evidence_sha256"] != fingerprint(runs[item["case_id"]][0]) or any(i["statut"] == "violation" for i in proof["report"]["invariants"]):
            raise ValueError("Relecture non liée à la réponse ou violation identifiée")
        reviews[item["case_id"]] = (path, proof)
    measurement_commit = linked['source_commit'] if linked else commit
    cli_identities = prove_toolchains([p['origin'] for _, p in runs.values()],
        [p['origin'] for _, p in reviews.values()], smoke_receipts,
        {**toolchains(root, measurement_commit=measurement_commit), 'smoke_cli': smoke['smoke_cli']},
        measurement_commit=measurement_commit, root=root)
    public_output = output_outside(root, output)
    output = output_outside(root, public_output.with_name(public_output.name + '-originaux'))
    # Toutes les entrées sont refusées avant toute écriture si synthétiques ou incomplètes.
    output.mkdir(parents=True)
    wanted = [*CONFIGURATION, "upstream.json", "tests/cas-plugin.json", "scripts/run_codex_campaign.py",
              "docs/adr/0007-distribution-open-source-et-deploiement.md", "docs/deploiement-collectivite.md"]
    wanted += list(baseline["runtime_sha256"])
    wanted += list(baseline["toolchain_sha256"])
    wanted += ['scripts/measurement-cli.json', 'scripts/smoke-cli.json', 'scripts/toolchain-transition-0013.json']
    for name in wanted:
        target = output / name; target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / name, target)
    pieces = output / "tests/evidence/mesure-courante"; pieces.mkdir(parents=True)
    source_root = None
    if linked:
        # Copie fermée des originaux ; aucune réécriture de commit, statut ou avis.
        source_root = pieces / 'source-l14'
        index = json.loads((human_bundle / 'liaisons-humaines.json').read_bytes())
        for relative in ['liaisons-humaines.json', *index['files']]:
            source = human_bundle / relative
            destination = source_root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        load_bundle(root, source_root, baseline)
    native_runs, recorded, review_runs = [], [], []
    for case_id, (path, proof) in runs.items():
        destination = pieces / (case_id + ".json")
        if linked:
            original = source_root / f'campagne/{case_id}/reponse/session.json'
            proof = {**proof, 'original_session': binding(original, pieces),
                     'trace': binding(original.with_name('trace.jsonl'), pieces),
                     'source_bundle_root': source_root.relative_to(output).as_posix()}
            write_new(destination, seal(proof))
        else:
            shutil.copyfile(path, destination)
        relative = destination.relative_to(output).as_posix()
        native_runs.append({"case_id": case_id, "evidence_path": relative,
                            "evidence_sha256": fingerprint(destination), "technical_status": "passed", "failures": []})
        case = cases[case_id]
        resolution = linked['resolutions'][case_id] if linked else None
        recorded.append(qualified_run(case, proof, commit, relative, resolution,
                                      linked['source_commit'] if linked else commit))
        review_path, review_proof = reviews[case_id]
        destination = pieces / (case_id + "-review.json")
        if linked:
            original = source_root / f'campagne/{case_id}/relecture/session.json'
            review_proof = {**review_proof, 'evidence_sha256': fingerprint(pieces / (case_id + '.json')),
                            'original_session': binding(original, pieces),
                            'trace': binding(original.with_name('trace.jsonl'), pieces),
                            'source_bundle_root': source_root.relative_to(output).as_posix()}
            write_new(destination, seal(review_proof))
        else:
            shutil.copyfile(review_path, destination)
        review_runs.append({"case_id": case_id, "evidence_path": destination.relative_to(output).as_posix(),
                            "evidence_sha256": fingerprint(destination), "violations_textuelles": 0})
    native = {**campaign_data, "runs": native_runs}
    assistant = {**review, "runs": review_runs}
    # Copies exactes des pièces secondaires, jamais des répertoires de profils.
    for category, document, original in (("smoke", smoke, smoke_path), ("dcp", dcp, dcp_path)):
        directory = pieces / category; directory.mkdir()
        if category == "dcp":
            if copy_reference(root, original, directory / original.name) != dcp:
                raise ValueError("Référence DCP divergente avant assemblage")
            continue
        shutil.copyfile(original, directory / original.name)
        links = [r["proof"] for r in document["runs"]]
        for link in links:
            source = bound(original.parent, link)
            destination = directory / link["evidence_path"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists() and fingerprint(destination) != fingerprint(source):
                raise ValueError("Collision de pièces secondaires")
            if not destination.exists():
                shutil.copyfile(source, destination)
    # Les synthèses de campagne/relecture sont dérivées ; leurs originales restent liées.
    originals = [] if linked else [("native-original", campaign_dir / "summary.json"), ("review-original", review_dir / "summary.json")]
    for category, source in originals:
        shutil.copyfile(source, pieces / (category + ".json"))
    extra = {}
    for name, document in (("native_campaign", native), ("codex_smoke", smoke), ("dcp_measurement", dcp), ("assistant_review", assistant)):
        if name in {"codex_smoke", "dcp_measurement"}:
            category, source = ("smoke", smoke_path) if name == "codex_smoke" else ("dcp", dcp_path)
            destination = pieces / category / source.name
            extra[name] = binding(destination, output)
            continue
        destination = pieces / (name + ".json")
        # Les synthèses relocalisées ne réutilisent pas un sceau périmé.
        write_new(destination, seal({k: v for k, v in document.items() if k != "payload_sha256"}))
        extra[name] = binding(destination, output)
    version = json.loads((root / ".codex-plugin/plugin.json").read_bytes())["version"]
    evidence = {"plugin_version": version, "plugin_commit": commit,
        **cli_identities,
        "upstream_commits": {n: s["commit"] for n, s in upstream.items()}, "runs": recorded,
        "review": linked['human'] if linked else {"human_legal_validation": False}, "release_ready": bool(linked),
        "distribution": {"scope": "open_source", "ready": True, "blockers": [],
            "decision_path": "docs/adr/0007-distribution-open-source-et-deploiement.md", "proofs": extra},
        "deployment": {"ready": bool(linked), "blockers": [] if linked else ["Avis praticien non délivré"],
            "reservations": linked['human']['reservations'] if linked else {}, "note_path": "docs/deploiement-collectivite.md"},
        "native_campaign": {"status": "passed", "plugin_commit": commit, "evidence_path": extra["native_campaign"]["evidence_path"]},
        "codex_smoke": {"status": "passed", "plugin_commit": commit, "evidence_path": extra["codex_smoke"]["evidence_path"]},
        "skill_measurements": {"dcp-fpt": {"status": "passed", "upstream_commit": upstream["dcp-fpt"]["commit"],
            "evidence_path": extra["dcp_measurement"]["evidence_path"]}}}
    if linked:
        evidence['review'] = human_review_fields(linked, binding(source_root / 'liaisons-humaines.json', output))
        evidence['measurement_commit'] = linked['source_commit']
    if candidate(root, commit) != baseline:
        raise ValueError("Candidat divergent avant finalisation")
    # Cette sortie privée conserve les originaux ; elle n'est jamais à commiter.
    errors = _distribution_errors(output, evidence)
    if errors:
        raise ValueError("Qualificateur inchangé en refus : " + "; ".join(errors))
    destination = output / "tests/evidence" / ("release-" + version + ".json")
    write_new(destination, evidence)
    result = publish(output, public_output, destination.relative_to(output).as_posix())
    errors = distribution_errors(public_output, json.loads(result.read_bytes()))
    if errors:
        raise ValueError('Projection publique en refus : ' + '; '.join(errors))
    return result


def main() -> int:
    """Les avis Jo sont lus depuis leurs pièces liées ; fixtures et smoke absent refusés."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plugin-commit", required=True)
    parser.add_argument("--campaign-dir", type=Path, required=True)
    parser.add_argument("--smoke", type=Path, required=True)
    parser.add_argument("--dcp", type=Path, required=True)
    parser.add_argument("--review-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--human-bundle", type=Path)
    args = parser.parse_args()
    try:
        result = assemble(ROOT, args.plugin_commit, args.campaign_dir.resolve(), args.smoke.resolve(),
                          args.dcp.resolve(), args.review_dir.resolve(), args.output_dir,
                          args.human_bundle.resolve() if args.human_bundle else None)
        value = json.loads(result.read_bytes())
        print(json.dumps({"path": str(result), "human_legal_validation": value['review']['human_legal_validation']})); return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "blocked", "reason_type": type(exc).__name__,
                          "reason_sha256": digest(str(exc).encode()), "human_legal_validation": False})); return 2


if __name__ == "__main__":
    raise SystemExit(main())
