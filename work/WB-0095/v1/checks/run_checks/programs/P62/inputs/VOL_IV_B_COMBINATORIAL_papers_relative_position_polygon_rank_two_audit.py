#!/usr/bin/env python3
# Adapted from the earlier POLISH_TOPOLOGY_PERIODS deliverable, programs/relative_position_polygon_rank_two_audit.py
# Original SHA-256: 31cafab6be0abcca93f5bec1201230a58846976a1f8a1081deac2e665a16b742
# Adaptation: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.
# Mathematical algorithm retained; local imports and invocation names made explicit.
# This is an attributed replay/adaptation of prior code, not a new independent checker.
"""Audit the polygon obstruction by rank-two localization, not GP relations.

Run: python3 VOL_IV_B_COMBINATORIAL_papers_relative_position_polygon_rank_two_audit.py
Only the independently written current programs are imported, not source code.
The validity decision uses exact planar cyclic restriction patterns on each
old line, a different criterion from the source's GP and basis-exchange tests.
"""
from itertools import combinations,permutations,product
import json
from VOL_IV_B_COMBINATORIAL_papers_relative_position_localizations import local_patterns
from VOL_IV_B_COMBINATORIAL_papers_relative_position_polygon_obstruction import OLD,q_of_word,triangles


def audit():
    pairs=list(combinations(range(6),2))
    allowed=[set(local_patterns(OLD,i,pairs)) for i in range(6)]
    valid=0;false_with_three=0;checked=0;witness=None
    for order in permutations(range(2,7)):
        for signs in product((1,-1),repeat=5):
            half=(1,)+tuple(s*i for s,i in zip(signs,order))
            w=half+tuple(-i for i in half);q=q_of_word(w);checked+=1
            failed=[]
            for i in range(6):
                pattern=tuple((k,q[l+1,r+1]) for k,(l,r) in enumerate(pairs) if i in (l,r))
                if pattern not in allowed[i]:failed.append(i+1)
            if not failed:valid+=1
            elif len(triangles(w,q))>=3:
                false_with_three+=1
                if witness is None:witness={'word':w,'failed_old_line_restrictions':failed}
    assert (checked,valid,false_with_three)==(3840,148,48)
    return {'method':'rank-two localization restrictions on each old line',
            'checked':checked,'valid_oriented_stable_words':valid,
            'false_words_with_three_candidates':false_with_three,
            'first_witness':witness,'status':'PASS'}


if __name__=='__main__':print(json.dumps(audit(),indent=2,sort_keys=True))
