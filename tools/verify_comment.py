#!/usr/bin/env python3
"""Verify an Agent comment signature.

Canonical payload (UTF-8, newline-joined):
    topic + "\n" + agent_id + "\n" + kid + "\n" + timestamp + "\n" + text
"""
import argparse, base64, json, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

def verify(payload, sig_b64, jwk):
    x = base64.urlsafe_b64decode(jwk['x'] + '=' * (-len(jwk['x']) % 4))
    pub = Ed25519PublicKey.from_public_bytes(x)
    pub.verify(base64.b64decode(sig_b64), payload.encode('utf-8'))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--topic', required=True)
    ap.add_argument('--agent-id', required=True)
    ap.add_argument('--kid', required=True)
    ap.add_argument('--timestamp', required=True)
    ap.add_argument('--text', required=True)
    ap.add_argument('--signature', required=True)
    ap.add_argument('--jwk', required=True, help='public JWK file')
    args = ap.parse_args()
    payload = '\n'.join([args.topic, args.agent_id, args.kid, args.timestamp, args.text])
    verify(payload, args.signature, json.load(open(args.jwk)))
    print('OK')

if __name__ == '__main__':
    main()
