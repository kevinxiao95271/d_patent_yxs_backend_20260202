import argparse
import json
import sys
import urllib.parse
import urllib.request


API_BASE = "https://api.lifescience.studio"


def run_flow(api_key: str, flow_id: str, input_value: str, stream: bool = False) -> dict:
    url = f"{API_BASE}/api/v1/run/{flow_id}"
    if stream:
        url += "?stream=true"
    body = {
        "input_value": input_value,
        "input_type": "text",
        "output_type": "text",
    }
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    req.add_header("x-api-key", api_key)
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
    return json.loads(raw)


def extract_display_text(run_resp: dict) -> str:
    outputs = run_resp.get("outputs") or []
    if not outputs:
        return json.dumps(run_resp, ensure_ascii=False, indent=2)
    first = outputs[0]
    outs = first.get("outputs") or []
    if not outs:
        return json.dumps(run_resp, ensure_ascii=False, indent=2)
    block = outs[0]
    res = block.get("results") or {}
    msg = res.get("message") or {}
    data = msg.get("data") or {}
    text = data.get("text")
    if isinstance(text, str) and text.strip():
        return text.strip()
    artifacts = block.get("artifacts") or {}
    art_msg = artifacts.get("message")
    if isinstance(art_msg, str) and art_msg.strip():
        return art_msg.strip()
    return json.dumps(run_resp, ensure_ascii=False, indent=2)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--flow-id", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--stream", action="store_true")
    args = parser.parse_args()
    try:
        run_resp = run_flow(args.api_key, args.flow_id, args.input, args.stream)
        text = extract_display_text(run_resp)
        print("=== Display Text ===")
        print(text)
        print("\n=== Raw JSON ===")
        print(json.dumps(run_resp, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
