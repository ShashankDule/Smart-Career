# Test report

Executed locally with Python 3.15.2 and installed dependencies on 2026-11-11.

| Test | Expected | Actual | Result |
|---|---|---|---|
| `python -m compileall -q app run.py tests` | Python modules compile | Completed without syntax errors | PASS |
| Local server startup | Home page responds at `http://127.0.0.1:5000/` | HTTP 200 | PASS |
| Registration and authenticated redirect to resume builder | New student account created and signed in | Builder returned HTTP 200 | PASS |
| Resume create/save and preview | Resume saved and preview shows student name | Preview returned HTTP 200 with saved name | PASS |
| ATS analysis page | Analysis renders | HTTP 200 | PASS |
| PDF export | PDF response | `application/pdf` | PASS |
| DOCX export | Word document response | Correct DOCX MIME type | PASS |
| Job list and tracker add | Student can add job to own tracker | HTTP 200 and one owned application row | PASS |
| Application tracker page | Tracker renders | HTTP 200 | PASS |
| Password storage | Password not stored in plaintext and verifies | Hash differs; verification succeeds | PASS |
| Private route after logout | Anonymous request redirected to login | HTTP 302 | PASS |
| Interview practice page | Local question bank renders | HTTP 200 | PASS |
| Skills gap page | Role-based starter skills render | HTTP 200 | PASS |
| Account export | Own JSON data export responds | JSON attachment header | PASS |
| Password reset request page | Reset request form renders without exposing account state | HTTP 200 | PASS |
| Footer visual check | User attribution visible in browser | “Created by Shashank Dule” visible on home page | PASS |
| Admin counts overview | Admin can view aggregate student and application counts | Test admin receives HTTP 200 with both count labels | PASS |
| Synthetic dataset seed | Create 500 fictional profiles and sample tracking records | 500 synthetic accounts and 125 demo applications added locally; 1 pre-existing student remained | PASS |

The test suite was run with `python -m unittest discover -s tests -v`; 3 tests passed. A local browser check verified the home page and attribution footer, and the registration route returned HTTP 200. This is a smoke suite, not comprehensive security, cross-device/mobile, production database, or public deployment validation. Live feed and SMTP delivery were not tested because the required credentials are not configured. Warnings were emitted by dependency APIs and Python datetime usage; they did not fail these checks.
