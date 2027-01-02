Sashamine (sm/, MIT fork of Dopamine, already patched) and Sashileo (sl/).
Unzip into /home/claude (scripts use that path). Needs clang, lld, zip, python3-pil, fonts-quicksand.
SDK: github.com/theos/sdks, folder iPhoneOS16.5.sdk, into /home/claude/sdks/
Build: bash build.sh && rm -f /mnt/user-data/outputs/*.ipa && python3 pack.py && python3 pack2.py
Do not rerun patch.py or patch2.py (history only).
