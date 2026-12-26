# MoQCAST Internet-Draft submissions

The canonical source branch is `main`. On 14 October 2026, the three individual
`-00` drafts were submitted from commit
[`e21fcd50ede3ac0f08c2e58817ef50373052f02f`](https://github.com/Blockcast/moqcast-draft/tree/e21fcd50ede3ac0f08c2e58817ef50373052f02f).
Only the three standalone XML files were uploaded.

All three passed Datatracker validation, were authenticated by the author, and are
now posted as revision `-00`. This record does not claim RFC publication, working
group adoption, or implementation conformance.

These are correctly submitted as individual Internet-Drafts in the MoQ context.
Each XML has `workgroup=moq`, while the individual `draft-ramadan-moq-*` name
and the Datatracker status “Individual Submission” reflect that the MoQ working
group has not adopted them. MoQ chair approval/adoption is the later step that
would move an adopted document to the `draft-ietf-moq-*` naming convention.

| Draft | Submission receipt | Published document |
| --- | --- | --- |
| `draft-ramadan-moq-mmt-00` | [170369](https://datatracker.ietf.org/submit/status/170369/) | [MMT document](https://datatracker.ietf.org/doc/draft-ramadan-moq-mmt/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-00.txt) |
| `draft-ramadan-moq-multicast-00` | [170370](https://datatracker.ietf.org/submit/status/170370/) | [Multicast document](https://datatracker.ietf.org/doc/draft-ramadan-moq-multicast/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-00.txt) |
| `draft-ramadan-moq-fec-00` | [170371](https://datatracker.ietf.org/submit/status/170371/) | [FEC document](https://datatracker.ietf.org/doc/draft-ramadan-moq-fec/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-00.txt) |

## Uploaded XML checksums

The staged copies at `https://www.ietf.org/staging/<filename>` were independently
retrieved and compared byte for byte with the submitted commit. All three match.

```text
d423dd8271375bcb7981f2b6958e0c8938c7ed92bc8b58ac2fc5787a2271af08  draft-ramadan-moq-mmt-00.xml
7591c130ec8cfb519a496859a300ec4cb5f2b9b443177398b0373c1d768032dc  draft-ramadan-moq-multicast-00.xml
7c374dec94f1092db7f091d5b4298fdd9ee413f6a8336bf3132a3ef00c485961  draft-ramadan-moq-fec-00.xml
```

## Validation and submission procedure

The submitted XML was generated with mmark 2.2.48. XML parsing, xml2rfc rendering
and preparation, and all six repository contracts passed. idnits 3.1.0 reported
zero nits for all three XML files in submission mode. Datatracker also passed all
three drafts; its older idnits 2.17.1 reported one non-ASCII warning for MMT,
with zero errors or flaws.

To regenerate and validate a future revision, update each changed draft's
document name and explicit date, and rename it in `SET` and `FRONT` in
`tests/test_fec_split.py`: a draft named there that is not in the repository
fails the run. Then run from the repository root with mmark 2.2.48, xml2rfc,
xmllint, idnits, and pytest installed, plus the two Python packages that the
tests import (`python3 -m pip install raptorq==2.0.2 cryptography`); the run
fails without them. Another mmark version rewrites every XML file, so the script
stops unless `mmark` is 2.2.48. No test is skipped today; `-rs` would list one:

```sh
set -eu
mmark -version | grep -qx 2.2.48 || { echo "need mmark 2.2.48" >&2; exit 1; }
for md in draft-*.md; do
  stem=${md%.md}
  mmark "$md" > "$stem.xml"
  xmllint --noout --nonet "$stem.xml"
  xml2rfc --v3 --text --no-dtd "$stem.xml"
  idnits -m submission --no-progress --no-color -o simple "$stem.xml"
  [ "$(idnits -m submission --offline -f errors -o count "$stem.xml")" = 0 ] ||
    { echo "idnits found errors in $stem.xml" >&2; exit 1; }
done
python3 -m pytest -q -rs tests
```

idnits 3.1.0 exits with 0 even when it finds errors, so the script counts them
in a second run and stops if there are any. That run is offline: online, idnits
reports the error SUBMISSION_TYPE_UNEXPECTED on each of these drafts, because
their posted revisions have no stream. Read the output of the first run too, for
the warnings and for what only the online checks find. Upload the XML through
[Datatracker's submission form](https://datatracker.ietf.org/submit/), wait for
validation, verify the metadata, and select **Post submission**. Use the author
email and add `repo https://github.com/Blockcast/moqcast-draft` as a resource.
Complete the email authentication. Do not re-upload these pending `-00` drafts;
use their existing submission records.

The public JSON state endpoints allow confirmation without creating another
submission:

- <https://datatracker.ietf.org/api/submission/170369/status>
- <https://datatracker.ietf.org/api/submission/170370/status>
- <https://datatracker.ietf.org/api/submission/170371/status>

The three document pages and archive XML were verified after authentication; the
archive XML is byte-identical to the submitted source hashes above. Track future
revisions through the same Datatracker process and update the publication issue.

## draft-ramadan-mboned-mcast-manifest-00 (29 October 2026)

The MBONED individual draft was submitted on 29 October 2026 from the XML of
commit [`62b907ddd73754793041c49ef9ae01d49e1e1486`](https://github.com/Blockcast/moqcast-draft/tree/62b907ddd73754793041c49ef9ae01d49e1e1486)
on `main` (the content of `af8c814` with the explicit date set to the upload
day). Only the XML was uploaded, through the submission API
(`POST https://datatracker.ietf.org/api/submission`, which takes the same
email authentication round-trip as the form); the author completed the
authentication and the draft is posted as revision `-00`. It names
`workgroup=mboned` and is an individual submission, not an MBONED adoption.

| Draft | Submission receipt | Published document |
| --- | --- | --- |
| `draft-ramadan-mboned-mcast-manifest-00` | [171216](https://datatracker.ietf.org/submit/status/171216/) | [Manifest document](https://datatracker.ietf.org/doc/draft-ramadan-mboned-mcast-manifest/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-00.txt) |

The uploaded XML checksum, matched byte for byte against the archive copy after
posting:

```text
00f5fd777e39d1fdc84a35c5c2fd9949d44f6795db4e735a2f1d598668e89559  draft-ramadan-mboned-mcast-manifest-00.xml
```

Validation before upload: mmark 2.2.48, `xmllint --noout --nonet`, xml2rfc 3.34.0
with no unresolved anchors in the rendered text, idnits 3.1.0 with zero nits in
submission mode, and the 21 tests under `tests/` (`python3 -m pytest -q
tests`: 14 draft contracts in `tests/test_moqcast_contracts.py` and 7
Reed-Solomon vector checks in `tests/test_rs_vectors.py`). State endpoint:
<https://datatracker.ietf.org/api/submission/171216/status>.

## The 2 November 2026 batch

Seven drafts were submitted on 2 November 2026 from the XML of commit
[`5f4917291e2f0e58bdee9e4a813ff248537695e2`](https://github.com/Blockcast/moqcast-draft/tree/5f4917291e2f0e58bdee9e4a813ff248537695e2)
on `drafts/manifest-records-in-band` (#19): the four documents of the FEC split
of `draft-ramadan-moq-fec-01`, the `-02` revisions of the MMT and multicast
drafts, and the manifest draft's `-01`. Only the XML was uploaded, through the
submission API; the author completed each email authentication, and all seven
were posted between 18:22 and 18:23 UTC. Each is an individual submission:
the manifest draft names `workgroup=mboned`, the other six `workgroup=moq`.

| Draft | Submission receipt | Published document |
| --- | --- | --- |
| `draft-ramadan-moq-fec-core-00` | [172046](https://datatracker.ietf.org/submit/status/172046/) | [FEC core document](https://datatracker.ietf.org/doc/draft-ramadan-moq-fec-core/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-core-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-core-00.txt) |
| `draft-ramadan-moq-fec-block-codes-00` | [172047](https://datatracker.ietf.org/submit/status/172047/) | [Block codes document](https://datatracker.ietf.org/doc/draft-ramadan-moq-fec-block-codes/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-block-codes-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-block-codes-00.txt) |
| `draft-ramadan-moq-fec-catalog-00` | [172048](https://datatracker.ietf.org/submit/status/172048/) | [Catalog document](https://datatracker.ietf.org/doc/draft-ramadan-moq-fec-catalog/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-catalog-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-catalog-00.txt) |
| `draft-ramadan-moq-fec-multicast-00` | [172049](https://datatracker.ietf.org/submit/status/172049/) | [FEC multicast document](https://datatracker.ietf.org/doc/draft-ramadan-moq-fec-multicast/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-multicast-00.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-multicast-00.txt) |
| `draft-ramadan-moq-mmt-02` | [172050](https://datatracker.ietf.org/submit/status/172050/) | [MMT document](https://datatracker.ietf.org/doc/draft-ramadan-moq-mmt/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-02.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-02.txt) |
| `draft-ramadan-moq-multicast-02` | [172051](https://datatracker.ietf.org/submit/status/172051/) | [Multicast document](https://datatracker.ietf.org/doc/draft-ramadan-moq-multicast/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-02.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-02.txt) |
| `draft-ramadan-mboned-mcast-manifest-01` | [172052](https://datatracker.ietf.org/submit/status/172052/) | [Manifest document](https://datatracker.ietf.org/doc/draft-ramadan-mboned-mcast-manifest/) · [XML](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-01.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-01.txt) |

The uploaded XML checksums, matched byte for byte against the archive copies
after posting:

```text
2d66c2b2414a4ae8ad52bdaffde2e8fa6114d8eb98eea4c96ee75ff056feb8bb  draft-ramadan-moq-fec-core-00.xml
3644fe0a32fa55db866a757af513657600bc181e203b79ed45a6333fd43101bd  draft-ramadan-moq-fec-block-codes-00.xml
86952dc5ade97c0beeb75b62729e580bfa8735d0e8638d9fec444479acd25b37  draft-ramadan-moq-fec-catalog-00.xml
2dd8046146d240c26875db70cdcbf7f493d76a210fd4ac7026940d8cfb9495ff  draft-ramadan-moq-fec-multicast-00.xml
cf3c7f0b0558516d891b45b3630b065e6b50eb877cdba5bfdd649a1f2cbf62b9  draft-ramadan-moq-mmt-02.xml
74315f7566349d203aed03723582c63a5152ca038116b53fca2a35c1f0f64200  draft-ramadan-moq-multicast-02.xml
461aed019786a1ebc4ee36e77b7c8156b12a5b7f7fd206611bf40c61a284001b  draft-ramadan-mboned-mcast-manifest-01.xml
```

All seven drafts changed in the repository after that posting, and their next
revisions were posted on 21 November 2026 (below). The
checksums above are the posted copies'. The Datatracker takes a draft's next
posting only under the next number, so each changed working copy carries that
name. None of these names was posted at the time. The working copies cite one another at
these names, so they are posted together.

| Posted | Working copy | Changed by |
| --- | --- | --- |
| `draft-ramadan-moq-fec-core-00` | `draft-ramadan-moq-fec-core-01` | #30 |
| `draft-ramadan-moq-fec-block-codes-00` | `draft-ramadan-moq-fec-block-codes-01` | #41 |
| `draft-ramadan-moq-fec-catalog-00` | `draft-ramadan-moq-fec-catalog-01` | #30 |
| `draft-ramadan-moq-fec-multicast-00` | `draft-ramadan-moq-fec-multicast-01` | #24, #27, #28, #29, #30, #31, #34 |
| `draft-ramadan-moq-mmt-02` | `draft-ramadan-moq-mmt-03` | #24, #25, #27, #28, #30, #33, #34 |
| `draft-ramadan-moq-multicast-02` | `draft-ramadan-moq-multicast-03` | #28, #32, #35 |
| `draft-ramadan-mboned-mcast-manifest-01` | `draft-ramadan-mboned-mcast-manifest-02` | 85ca8d7 |

Among the MMT changes are one erratum (#25: an `iso-ssbg1-v1` AL-FEC entry
carries neither `num_of_repair_symbol_per_packet` nor
`num_of_symbol_element_per_source_symbol`, per ISO/IEC 23008-1 Table C.3) and
one change to the keyframe overlay (#27: its members include the FT=0 and FT=1
data units that govern each Random Access Point it covers, Section 7.4.2).
Another change, #28, lets an mmtp track send its objects as MoQ datagrams
(`mmtpMode` "mfu-datagram"). Each draft's newest change section lists its
changes.

Validation of the uploaded XML: each file is the output of mmark 2.2.48 for its
markdown; `xmllint --noout --nonet` passes; idnits 3.1.0 in submission mode
with `--offline` reports no nits for any of the seven. Run online after posting,
idnits adds only the two checks against the posted version itself (the version
exists, and it has no stream on the Datatracker). `python3 -m pytest -q tests`
gives 32 passed and 4 skipped (the libmmt in-band JSON is not published yet;
the raptorq package is not installed). The Datatracker's own validation passed
for all seven.

State endpoints: <https://datatracker.ietf.org/api/submission/172046/status> to
<https://datatracker.ietf.org/api/submission/172052/status>.

## The 21 November 2026 batch

Seven drafts were submitted on 21 November 2026 from the XML of commit
[`be88810df25dc37b6fa5f6ed9706582c6ebb2dba`](https://github.com/Blockcast/moqcast-draft/tree/be88810df25dc37b6fa5f6ed9706582c6ebb2dba)
on `main` (#41 and #42), dated 20 November 2026. These are the next revisions of
all seven drafts of the 2 November batch, after IETF 127. Only the XML was
uploaded, through the submission API, with `replaces=draft-ramadan-moq-fec` on
the FEC core document. The author email authentication was completed, and all
seven were posted between 06:48 and 06:50 UTC.

| Draft | Submission receipt | Published document |
| --- | --- | --- |
| `draft-ramadan-moq-fec-core-01` | [173032](https://datatracker.ietf.org/submit/status/173032/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-core-01.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-core-01.txt) |
| `draft-ramadan-moq-fec-block-codes-01` | [173033](https://datatracker.ietf.org/submit/status/173033/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-block-codes-01.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-block-codes-01.txt) |
| `draft-ramadan-moq-fec-catalog-01` | [173034](https://datatracker.ietf.org/submit/status/173034/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-catalog-01.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-catalog-01.txt) |
| `draft-ramadan-moq-fec-multicast-01` | [173035](https://datatracker.ietf.org/submit/status/173035/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-multicast-01.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-fec-multicast-01.txt) |
| `draft-ramadan-moq-mmt-03` | [173036](https://datatracker.ietf.org/submit/status/173036/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-03.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-mmt-03.txt) |
| `draft-ramadan-moq-multicast-03` | [173037](https://datatracker.ietf.org/submit/status/173037/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-03.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-moq-multicast-03.txt) |
| `draft-ramadan-mboned-mcast-manifest-02` | [173038](https://datatracker.ietf.org/submit/status/173038/) | [XML](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-02.xml) · [TXT](https://www.ietf.org/archive/id/draft-ramadan-mboned-mcast-manifest-02.txt) |

The uploaded XML checksums, matched byte for byte against the archive copies
after posting:

```text
b7c47b5792a9298391e033c6e3bfb25a460bffb807547988d7f2dfcf3b7fbcba  draft-ramadan-moq-fec-core-01.xml
fd8638d2fc63d2e76dd9e2deadce549bd3fd5ee2dcbe29fd8789e0de359510e1  draft-ramadan-moq-fec-block-codes-01.xml
7f6fa9cbcdb1b3a30de1ddfd152de6091445bd3ec2b183697c67f9270d02b677  draft-ramadan-moq-fec-catalog-01.xml
8a1e9fe85c383949ac61abf2b095ed7a45f1c73ca94d2adf53ee95ae6816b841  draft-ramadan-moq-fec-multicast-01.xml
58573f43b842bc47c35ebc0248bf112fd33e8599e31b6bec8c5ac02d7e90d74f  draft-ramadan-moq-mmt-03.xml
c672d96a759e420c71bbd04eb19ce17185861922a6cd0a96e98f06cd51f0e0fd  draft-ramadan-moq-multicast-03.xml
bad2a2694c7b958576f8b81520062c9f2f765a3b4d3130f74dd9a3a5ffedb09e  draft-ramadan-mboned-mcast-manifest-02.xml
```

Validation of the uploaded XML:
- each file is the output of mmark 2.2.48 for its Markdown;
- `xmllint --noout --nonet` passes;
- idnits 3.1.0, run offline in submission mode, reports no nits for any of the seven.

The Datatracker's submission checks passed for all seven, and its idnits 2.17.1
found no nits. Its idnits 3 reported one error on each,
SUBMISSION_TYPE_UNEXPECTED: the XML names a stream, but the posted version has
no stream on the Datatracker. The Datatracker says that error does not affect a
submission. `python3 -m pytest -q tests` gives 44 passed and 4 skipped.

The Datatracker records the FEC core document's relation to
`draft-ramadan-moq-fec` as "possibly replaces" until it is confirmed on the
document's replaces page.

State endpoints: <https://datatracker.ietf.org/api/submission/173032/status> to
<https://datatracker.ietf.org/api/submission/173038/status>.

## Before the next revision

The next revisions wait for draft-ietf-moq-transport-24, which had not been
posted on 22 December 2026. The numbers below are pull requests of
moq-wg/moq-transport, as they stood on that day.

The editor's copy has taken in 15 pull requests since -23. None of them moves a
section that these drafts cite. Two need a check or a change here:

- #2069 (merged on 19 December 2026): a subscription has at most one open fill
  fetch stream, and a REQUEST_UPDATE with FILL_PARAMETERS resets the open one.
  An update without FILL_PARAMETERS leaves it open, even one that pauses the
  subscription. Check multicast Section 6.3 (the pause, and the FILL_PARAMETERS
  after a resume) and multicast Section 7.2.7 (the catalog re-fetch on an
  unknown `kid`, which resets the fill of a join that is still running).
- #2067 (merged on 3 December 2026): FIRST_OBJECT and END_OF_GROUP are flags of
  each object on a subgroup stream, no longer bits of the SUBGROUP_HEADER.
  Change "the stream's FIRST_OBJECT bit" in fec-core Sections 5.7 and 12.

The other 13 (#2005, #2049, #2055, #2056, #2057, #2060, #2064, #2071, #2078,
#2079, #2083, #2085, #2088) need no change here.

Of the 27 open pull requests, these would change a parameter or a rule that
these drafts cite:

- #2076 removes LOCATION_FILTER from FILL_PARAMETERS. The current-group join
  becomes a SUBSCRIBE with Relative Start (0x01), StartGroup 1, and a
  FILL_PARAMETERS parameter. That join is in mmt Section 6.1 step 3, fec-core
  Appendix E.1 (figure and text) and multicast Section 6 (the join list).
  Multicast Sections 6.3 and 7.2.7 send it in a REQUEST_UPDATE, which would then
  have to carry the LOCATION_FILTER itself.
- #2033 describes the same join but still allows LOCATION_FILTER in
  FILL_PARAMETERS. Without it there, the publisher may send the current group on
  the subscription instead of a fill fetch stream. The places are the same.
- #2035 moves the rule on FILL_PARAMETERS in a paused subscription from
  transport Section 3.4.1 to the PAUSED parameter: multicast Section 6.3.
- #2090 folds OBJECTID_FILTER into a new parameter, OBJECT_FILTERS: mmt
  Section 4.3.1 (the FETCH of missing objects).
- #2068 adds OBJECT_STREAM, a second way to mark the first object of a
  subgroup: fec-core Sections 5.7 and 12.
- #2089 ends the Specification Required range of the "MOQ Properties" registry
  at 0x27FF instead of 0x37FF: fec-core Section 15.1 and
  `tests/test_fec_split.py`. The value 0x85 stays inside.
- #1957 and #2030 each replace the DEFAULT_PUBLISHER_PRIORITY Track Property, and
  a duplicate with another priority no longer makes the track malformed: fec-core
  Sections 5.7, 8.6 and 11, catalog Section 3.2. No update since 26 October 2026.
- #2023 makes PRIOR_GROUP_ID_GAP a Subgroup Property on streams: fec-core
  Sections 6.2 and 7.6, mmt Section 4.4.1. No update since 26 October 2026.

Any -24 renumbering moves the cited sections. Update `TRANSPORT_23` in
`tests/test_fec_split.py` from the posted -24 text, then fix each citation the
test flags. The test cannot see every stale citation: a number that moved but is
still in the table passes when its section has no parameter name. #2068, for
example, would make 11.3.2 "Subgroup Header", which is "Closing Subgroup
Streams" now. So compare the title of each cited section with what the draft
cites it for. Outside the change logs, the test does not read two citations in
fec-core: "and Section 10.7 lets no relay" (Section 5.6) and "its Section 7.9"
(Section 12).

Review items left for that revision:

- fec-core Section 14.4: a receiver that uses SUBSCRIBE_TRACKS for a repair
  namespace SHOULD set PAUSED to 1 and resume only the layers it chooses.
- fec-core Section 8.6: say that the unit carries the Publisher Priority only
  when the object has an FEC Delivery Info Property.
- draft-ietf-moq-cmsf-02, posted on 16 December 2026, moved the `cmaf` packaging
  value from Section 3.5.1 to 3.7.1: mmt Section 13.1. Its Section 3.1 now also
  allows a CMAF header in a Track Property: fec-core Section 13.2. No test reads
  the citations of cmsf.
