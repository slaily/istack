# Code

Load when the code handles requests, auth, files, shell, outbound HTTP, crypto, or deserialization.

## Access control

- Check every handler that loads a record by ID for an owner or tenant filter in the query itself.
- Check list, export, search, and bulk endpoints separately. They often skip the check the single-record endpoint has.
- Check that role and permission come from the server session, not from the request body, a header, or a JWT claim the client can choose.
- Check mass assignment: a request body bound to a model can set `role`, `tenant_id`, `is_admin`, or `owner_id`.
- Avoid: trusting a check in the UI or the API gateway alone → require the check in the handler or the data layer.
- Avoid: `findById(id)` then `if (record.owner !== user)` scattered per handler → one scoped query (`where id = ? and tenant_id = ?`).

## Authentication and sessions

- Check JWT verification pins the algorithm and rejects `none`. Check expiry, audience, and issuer.
- Check that password reset, magic link, and invite tokens are single-use, expire, and are bound to one account.
- Check that login, reset, and OTP endpoints are rate limited per account and per IP.
- Check that session IDs rotate on login and privilege change.
- Avoid: `jwt.decode` without verification → `jwt.verify` with a fixed algorithm list.
- Avoid: different errors for "no such user" and "wrong password" → one error.

## Injection

- Trace every string concatenation or interpolation into SQL, NoSQL filters, shell, LDAP, XPath, templates, and log lines.
- Check NoSQL filters for operator injection: a JSON body can turn `{"user": x}` into `{"user": {"$ne": null}}`.
- Check server-side templates rendered from user-supplied template strings.
- Search the framework's escape hatches first: `raw(`, `.extra(`, `text(`, `dangerouslySetInnerHTML`, `|safe`, `v-html`, `mark_safe`, `shell=True`, `eval`. Frameworks escape and parameterize everywhere else.
- Avoid: `subprocess.run(f"cmd {x}", shell=True)` → an argument list, with `--` before user values.
- Avoid: escaping by hand → the driver's parameter binding.

## Outbound requests (SSRF)

- Find every place the server fetches a user-supplied URL: webhooks, image import, link preview, PDF render, OAuth callbacks.
- Check that the code resolves DNS, blocks private, loopback, link-local, and cloud metadata ranges (`169.254.169.254`, `fd00:ec2::254`), and connects to the resolved IP.
- Check that redirects are disabled or each hop is checked again.
- Avoid: a hostname string blocklist → resolve, then check the IP.
- Avoid: check then fetch with a second DNS lookup → connect to the IP you checked.

## Files and paths

- Check every path built from user input for `..`, absolute paths, and symlinks. Resolve the path and confirm it stays under the base directory.
- Check archive extraction for zip slip and size bombs.
- Check uploads for content type taken from the client, and for files served back from the same origin.
- Avoid: `startsWith(base)` on the raw path → compare the resolved real path.

## Deserialization and parsing

- Flag `pickle`, `marshal`, `yaml.load` without `SafeLoader`, Java native serialization, and `BinaryFormatter` on any input that crosses a trust boundary.
- Check XML parsers for external entities.
- Check object merges of user JSON into objects for prototype pollution (`__proto__`, `constructor`).
- Avoid: signing a pickle to make it safe → a data-only format such as JSON.

## Crypto and secrets

- Flag `Math.random`, `random.random`, or a timestamp used for tokens, IDs that grant access, or nonces.
- Flag `==` on secrets, MACs, or tokens. Require constant-time comparison.
- Flag password hashing with anything but argon2id, scrypt, or bcrypt.
- Flag secrets in code, logs, error responses, URLs, and client bundles.
- Avoid: a custom encryption scheme or ECB mode → the platform's authenticated encryption (AES-GCM, libsodium).

## Errors and edge cases

- Check that an exception, timeout, or missing value in an auth, payment, or validation path denies the action.
- Check that error responses do not return stack traces, SQL, or internal hostnames.
- Check check-then-act races on balances, coupons, quotas, and one-time tokens.
- Avoid: `catch` that logs and continues in a security check → deny and return.
- Avoid: read balance, then write balance → an atomic update or a row lock.

## Browser

- Check `Access-Control-Allow-Origin` that reflects the request origin with credentials allowed.
- Check cookies for `HttpOnly`, `Secure`, and `SameSite`.
- Check state-changing GET routes and missing CSRF protection on cookie-authenticated forms.
- Check open redirects in `next`, `returnTo`, and `redirect_uri` parameters.
- Avoid: a regex allowlist of origins without anchors → an exact-match set.
