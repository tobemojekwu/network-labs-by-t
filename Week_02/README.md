# Week 02: Foundations of Network Security

Run `python generate_keys.py`, then `python receiver.py` in one terminal and `python sender.py` in another, all inside this folder. RSA-OAEP protects the random AES key; AES-CFB encrypts the message. TCP delivers bytes. The lab uses JSON/base64 instead of unsafe pickle deserialisation; CFB alone does not authenticate messages. For production use authenticated encryption and verified public keys. Never publish private keys.

Peer work: exchange Week 1 postings and gap analyses with a classmate; identify two shared gaps, one unique strength and write a genuine joint 150-word reflection. See the [peer feedback record](peer_feedback.md).

## Reflection notes from the assistant-run test
RSA and AES have different roles in this exercise: RSA protects the AES key, while AES encrypts the message. This matters because the receiver needs the right key to recover the original text. In the assistant-run local test, the decrypted message matched what was sent. The exercise does not verify the public key or detect message tampering; authenticated encryption and key verification would improve it.

## Personal reflection

I think working with a peer is useful when checking code, because a second person can spot assumptions I might miss, especially around authentication.

**Pending:** My observations on the encrypted exchange and the record of the actual peer discussion.

## Execution evidence
See the [recorded output](evidence.txt) for the assistant-run local exchange. The decrypted text matched the sender's message. This demonstrates the local round trip, not authentication or verification of the public key. Run it yourself and record your own observations if required by your course.
