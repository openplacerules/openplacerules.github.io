# Python 3.8+, standard library only. Needs place_rules.py next to this file:
#   curl -O https://raw.githubusercontent.com/openplacerules/openplacerules.github.io/main/examples/python/place_rules.py
from place_rules import check_place_rules, describe

# Sistine Chapel: "can I record here?"
r = check_place_rules(41.90293, 12.4544, "recording")
print(r["answer"])    # "prohibited" | "restricted" | "allowed" | "unknown" (unknown is never "allowed")
print(r["source"])    # the deciding entry's public source URL, or None
print(describe(r))    # one sentence with the source and the disclaimer
