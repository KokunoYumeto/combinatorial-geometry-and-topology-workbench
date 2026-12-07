# Exact citation and credit correction proposals

Frozen: 2026-12-07T09:14:28.673257+00:00

Model: GPT-6 Astra Pro; mode: ChatGPT Work; effort selector not exposed. These proposals do not edit the source. Root must separately check them before insertion.

## FIRAT2021_PUBLISHED_LOCATOR

Publisher JHEP08(2021)035: (3.11),(3.13),(3.14a) printed p14; (3.23) p16; (3.30),(3.31) p22; (3.32) p23; (3.33),(3.34) p24. Thus pp14–17 and22–24 contain every cited equation; 24–25 omits equations3.30–3.32.

Old literal (one occurrence):
```tex
His equations (3.11), (3.13), (3.14a), (3.23) and (3.30)--(3.34), pp.~14--17 and 24--25, give the projective connection, hypergeometric solutions, connection coefficients and local mapping-radius construction for general boundary data.
```

New literal:
```tex
His equations (3.11), (3.13), (3.14a), (3.23) and (3.30)--(3.34), pp.~14--17 and 22--24, give the projective connection, hypergeometric solutions, connection coefficients and local mapping-radius construction for general boundary data.
```

## HUA_PUBLIC_PROOF_CREDIT

Actual archived Hua annotation at immutable fb5f002006fcb00bbdcf0b836ea97bd43ffbad24 lines734–788 contains the extremal-length objection. Public Radius v3 Section7 Proposition7.4 explicitly credits Hua and gives a full proof. Public Radius author comments report removal of the working-file citation at Hua’s request. This is public-history context, not a received instruction to remove the target citation; the replacement preserves his mathematical credit and cites the self-contained public proof.

Old literal (one occurrence):
```tex
The annotations of Hua's edition of cote~67 \citep{Hua67} contain an extremal-length objection to the orange picture at finite length; it is credited in our paper on the radius domain \citep[Section~7]{OwnRadius}.
```

New literal:
```tex
Hua's extremal-length objection to the orange picture at finite length is credited and proved in full in our paper on the radius domain \citep[Section~7, Proposition~7.4]{OwnRadius}.
```

## HUA_UNCITED_BIB_REMOVAL

With HUA_PUBLIC_PROOF_CREDIT accepted, no target citation uses Hua67. Retain the immutable historical original locator and byte hash in this record and the source/history report.

Old literal (one occurrence):
```tex
\bibitem[Hua(n.d.)]{Hua67}
Hua, M. (n.d.). \emph{Annotations to Grothendieck's conformal-surgery notes, cote~67} [Editorial mathematical commentary]. Grothendieck project. \url{https://github.com/Commutator-IO/grothendieck-project/blob/main/transcripts/67/67.modern.tex}.


```

New literal:
```tex

```

## Evidence

[
  {
    "path": "/tmp/paper88_primary_sources/Firat2021_published.pdf",
    "sha256": "f13552e566fca5da002f9402cb5707171a926467ebd9977a194ea2dd4bba2328",
    "url": "https://link.springer.com/content/pdf/10.1007/JHEP08(2021)035.pdf",
    "actual_pages_read": "Physical15–18 and23–26; printed14–17 and22–25"
  },
  {
    "path": "/tmp/paper88_primary_sources/radius_public_v3.tex",
    "sha256": "4a7ef9430de5262f9f938ed21d49793a7d7109ce43f9b553bbc5bbf1e64d544c",
    "url": "https://hexagonmath.org/api/v1/works/2612.00008v3/source?path=canonical_caps_conformal_radii.tex",
    "locator": "Section7 Proposition7.4, source1218ff"
  },
  {
    "url": "https://github.com/Commutator-IO/grothendieck-project/blob/fb5f002006fcb00bbdcf0b836ea97bd43ffbad24/transcripts/67/67.modern.tex",
    "sha256": "c78b1edd22db37ea7c8e96467dd9b9e5035770ef3cdc16d5fd4daabaf79860c3",
    "locator": "actual annotation lines734–788"
  }
]

The working-file source remains a verified historical source. No claim is made that the public request authorizes an instruction in this session. The proposed public-proof citation follows the parent’s explicit source-credit request and preserves Hua’s attribution.
