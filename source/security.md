# Security

How to report security issues in Mercurial, and the list of the issues fixed so far.

## Reporting a vulnerability

Please do **not** report security issues on the public issue tracker or mailing lists.
Instead, send them to <mercurial-security@lists.mercurial-scm.org>. The archives of this
list are only available to its members and its subscriptions are moderated, so that
issues can be discussed privately until a fix is released.

A report should describe the affected versions and configuration and the impact of the
issue. It should come with a reproducer: a self-contained and documented test in
Mercurial's `.t` format, like the ones in the `tests/` directory of the repository. If
the issue cannot easily be reproduced that way, explain why convincingly instead.

You do not need to send a fix: the maintainers almost never fix an issue the same way as
the reporter, so a clear reproducer helps them much more.

If you do not get an answer or need to escalate a matter, the
[Steering Committee](./steering-committee.md) can be reached at mercurial-steering AT
mercurial-scm.org.

## How issues are handled

1. The members of the security list acknowledge the report and assess its impact.
2. A fix is prepared privately, and a CVE is requested when relevant.
3. Downstream packagers (distributions, extensions, etc.) are told a little in advance
   that a security release is coming, and may get access to the fixes a day or two before
   it.
4. The fix is published in a minor release, announced in the [news](./news.md) with the
   `security` tag and documented in the [release notes](./relnotes.md).
5. The issue receives an `HG-SA-YYYY-NN` identifier and is added to the log below.

## Supported versions

Security fixes are released for the current stable series. They are backported to older
series when the maintainers deem it worthwhile, or on request when the backport is
doable.

## Security advisories

Identifiers are numbered in the order of the releases fixing the issues, within the year
of the first release containing the fix.

| ID                                                            | CVE                                                                   | Summary                                                                                        | Fixed in                                               |
| ------------------------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| <a id="HG-SA-2025-02" href="#HG-SA-2025-02">HG-SA-2025-02</a> | —                                                                     | Vulnerability in the vendored zstd library, fixed by upgrading to python-zstandard 0.23.0      | [7.0.1](./relnotes/7.0.md), [6.9.5](./relnotes/6.9.md) |
| <a id="HG-SA-2025-01" href="#HG-SA-2025-01">HG-SA-2025-01</a> | [CVE-2025-2361](https://www.cve.org/CVERecord?id=CVE-2025-2361)       | Cross-site scripting (XSS) in hgweb                                                            | [6.9.4](./relnotes/6.9.md)                             |
| <a id="HG-SA-2022-01" href="#HG-SA-2022-01">HG-SA-2022-01</a> | —                                                                     | `narrowacl` not enforced when widening a narrow clone                                          | [6.1.3](./relnotes/6.1.md)                             |
| <a id="HG-SA-2019-01" href="#HG-SA-2019-01">HG-SA-2019-01</a> | [CVE-2019-3902](https://www.cve.org/CVERecord?id=CVE-2019-3902)       | Symlinks and subrepositories can defeat path auditing and write files outside the repository   | [4.9](./relnotes/4.9.md)                               |
| <a id="HG-SA-2018-06" href="#HG-SA-2018-06">HG-SA-2018-06</a> | —                                                                     | Out-of-bounds access through negative parents read from a revlog                               | [4.8.1](./relnotes/4.8.md)                             |
| <a id="HG-SA-2018-05" href="#HG-SA-2018-05">HG-SA-2018-05</a> | [CVE-2018-17983](https://www.cve.org/CVERecord?id=CVE-2018-17983)     | Out-of-bounds read when parsing a malformed manifest entry                                     | [4.7.2](./relnotes/4.7.md)                             |
| <a id="HG-SA-2018-04" href="#HG-SA-2018-04">HG-SA-2018-04</a> | [CVE-2018-13346](https://www.cve.org/CVERecord?id=CVE-2018-13346)     | Memory safety issues in binary patch decoding (`mpatch`), found by fuzzing (OVE-20180430-0004) | [4.6.1](./relnotes/4.6.md)                             |
| <a id="HG-SA-2018-03" href="#HG-SA-2018-03">HG-SA-2018-03</a> | [CVE-2018-13347](https://www.cve.org/CVERecord?id=CVE-2018-13347)     | Memory safety issues in binary patch decoding (`mpatch`), found by fuzzing (OVE-20180430-0002) | [4.6.1](./relnotes/4.6.md)                             |
| <a id="HG-SA-2018-02" href="#HG-SA-2018-02">HG-SA-2018-02</a> | [CVE-2018-13348](https://www.cve.org/CVERecord?id=CVE-2018-13348)     | Memory safety issues in binary patch decoding (`mpatch`), found by fuzzing (OVE-20180430-0001) | [4.6.1](./relnotes/4.6.md)                             |
| <a id="HG-SA-2018-01" href="#HG-SA-2018-01">HG-SA-2018-01</a> | [CVE-2018-1000132](https://www.cve.org/CVERecord?id=CVE-2018-1000132) | Permissions bypass in the HTTP server for wire protocol commands and `batch`                   | [4.5.2](./relnotes/4.5.md)                             |
| <a id="HG-SA-2017-05" href="#HG-SA-2017-05">HG-SA-2017-05</a> | [CVE-2017-17458](https://www.cve.org/CVERecord?id=CVE-2017-17458)     | Code execution through Git subrepositories; Git and Subversion subrepos disabled by default    | [4.4.1](./relnotes/4.4.md)                             |
| <a id="HG-SA-2017-04" href="#HG-SA-2017-04">HG-SA-2017-04</a> | —                                                                     | hgwebdir read `web.template` from untrusted configuration                                      | [4.3.2](./relnotes/4.3.md)                             |
| <a id="HG-SA-2017-03" href="#HG-SA-2017-03">HG-SA-2017-03</a> | [CVE-2017-1000116](https://www.cve.org/CVERecord?id=CVE-2017-1000116) | Shell injection through ssh hostnames starting with `-oProxyCommand`                           | [4.3](./relnotes/4.3.md), [4.2.3](./relnotes/4.2.md)   |
| <a id="HG-SA-2017-02" href="#HG-SA-2017-02">HG-SA-2017-02</a> | [CVE-2017-1000115](https://www.cve.org/CVERecord?id=CVE-2017-1000115) | Incomplete symlink auditing allows writing files outside the repository                        | [4.3](./relnotes/4.3.md), [4.2.3](./relnotes/4.2.md)   |
| <a id="HG-SA-2017-01" href="#HG-SA-2017-01">HG-SA-2017-01</a> | [CVE-2017-9462](https://www.cve.org/CVERecord?id=CVE-2017-9462)       | `hg serve --stdio` could grant authorized users access to the Python debugger                  | [4.1.3](./relnotes/4.1.md)                             |
| <a id="HG-SA-2016-03" href="#HG-SA-2016-03">HG-SA-2016-03</a> | [CVE-2016-3069](https://www.cve.org/CVERecord?id=CVE-2016-3069)       | Arbitrary code execution when converting Git repositories with hostile names                   | [3.7.3](./relnotes/3.7.md)                             |
| <a id="HG-SA-2016-02" href="#HG-SA-2016-02">HG-SA-2016-02</a> | [CVE-2016-3068](https://www.cve.org/CVERecord?id=CVE-2016-3068)       | Arbitrary code execution through Git subrepository URLs on clone                               | [3.7.3](./relnotes/3.7.md)                             |
| <a id="HG-SA-2016-01" href="#HG-SA-2016-01">HG-SA-2016-01</a> | [CVE-2016-3630](https://www.cve.org/CVERecord?id=CVE-2016-3630)       | Remote code execution through bounds-checking errors in binary delta decoding                  | [3.7.3](./relnotes/3.7.md)                             |
| <a id="HG-SA-2014-02" href="#HG-SA-2014-02">HG-SA-2014-02</a> | [CVE-2014-9462](https://www.cve.org/CVERecord?id=CVE-2014-9462)       | Command injection through insufficient shell quoting of ssh repository paths                   | [3.2.4](./relnotes/3.2.md)                             |
| <a id="HG-SA-2014-01" href="#HG-SA-2014-01">HG-SA-2014-01</a> | [CVE-2014-9390](https://www.cve.org/CVERecord?id=CVE-2014-9390)       | Case folding, HFS+ ignored codepoints and Windows short names could overwrite `.hg` files      | [3.2.3](./relnotes/3.2.md)                             |
| <a id="HG-SA-2008-03" href="#HG-SA-2008-03">HG-SA-2008-03</a> | —                                                                     | Incomplete path auditing, including case folding of `.hg` (issue1450)                          | [1.1.2](./relnotes/1.1.md)                             |
| <a id="HG-SA-2008-02" href="#HG-SA-2008-02">HG-SA-2008-02</a> | —                                                                     | hgweb ignored the `allowpull` permission when pulling                                          | [1.0.2](./relnotes/1.0.md)                             |
| <a id="HG-SA-2008-01" href="#HG-SA-2008-01">HG-SA-2008-01</a> | [CVE-2008-2942](https://www.cve.org/CVERecord?id=CVE-2008-2942)       | Git-style patches could touch files outside the repository                                     | [1.0.2](./relnotes/1.0.md)                             |
