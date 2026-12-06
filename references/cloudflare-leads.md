# Cloudflare lead collection and digest

Use for a static site with a same-origin Cloudflare Worker. Run commands from the site Worker folder. Replace uppercase placeholders. Use the existing Worker, database and widget when they already serve the site.

## 1. Prepare

1. Record the live origin, Worker name, database name, sender domain, verified inbox, consent version and local digest times.
2. Choose the entry point. For Worker-hosted static files, bind `ASSETS` and run the Worker first for `/api/contact`. For a separately hosted site, route only `/api/contact` on its proxied hostname to the Worker.
3. Run `npx wrangler login`. Run `npx wrangler whoami`. Confirm the expected account.

## 2. Connect D1

1. For a new site, run `npx wrangler d1 create SITE_LEADS_DB`.
2. Set the real database name and ID in `[[d1_databases]]` in `wrangler.toml`. Set the binding to `DB`. Replace any all-zero placeholder ID.
3. Run `npx wrangler d1 migrations apply SITE_LEADS_DB --remote` with the supplied leads migration. For an existing database, check the migration history and schema before making changes.
4. Open **D1 → database → Console**. Run `PRAGMA table_info(leads);`. Confirm the columns for ID, channel, contact, consent version, creation time, notification and email message ID.

## 3. Connect the form

1. Create or select a Turnstile widget. Allow the exact production hostname. Put its public site key in the form. Set action to `contact`.
2. Run `npx wrangler secret put TURNSTILE_SECRET`. Paste the secret key for that same widget into the Wrangler prompt. Keep it in Cloudflare.
3. Set `SITE_ORIGIN` to the exact production origin without a trailing slash. Match `CONSENT_VERSION` in the Worker and form.
4. Validate contact and affirmative, channel-specific consent in the browser. Execute Turnstile after validation. On success, POST to `/api/contact` with `id`, `channel`, `contact`, `consent`, `consentVersion` and `token`. Use a UUID for the ID. Reuse it for a retry of the same submission. Obtain a fresh token for each attempt.
5. Validate the request, consent, contact, Turnstile hostname and action on the Worker. Write to D1 before returning success. Return the success state only after the server confirms storage.

## 4. Schedule the digest

1. In **Compute → Email Service**, use a domain onboarded for sending. Verify the business inbox under **Destination addresses**.
2. Set `LEAD_FROM` to the approved sender on that domain. Run `npx wrangler secret put LEAD_TO` and enter the verified inbox. Keep the destination fixed in the Worker. Use a sender allowlist for the `LEAD_EMAIL` binding.
3. Export `scheduled` from the deployed Worker entry point. Set `[triggers]` in the deployed Wrangler file. Convert the agreed local times to UTC. Reference example for 08:00 and 20:00 Kampala time:

```toml
[triggers]
crons = ["0 5,17 * * *"]
```

4. Save new leads as `pending` when email is enabled. At each scheduled run, select pending leads through the run time. Send one digest. If the selection is empty, exit. After email acceptance, mark only the selected IDs `accepted` and record the message ID. If the email fails, leave the leads pending.
5. Preserve the earlier notification states. Leave old `disabled` and `accepted` records out of the digest unless the owner explicitly requests a backfill.

## 5. Deploy and verify

1. Run `npx wrangler deploy` or use the site's configured Git deployment. Check the live hostname and schedule. Run `npx wrangler secret list` to check the secret names.
2. Submit without consent. Confirm the inline error and no D1 insert.
3. Submit a labeled test with consent in a normal browser. Complete Turnstile if requested. Confirm the actual test record in D1. Use the test ID or an exact test contact when you filter.
4. Test the scheduled handler locally with zero leads, multiple leads and an email failure. At the next live run, confirm one digest in the verified inbox and matching `accepted` rows with the same message ID. Verify that an empty run sends nothing. Mark inbox delivery unverified until observed.

```sql
SELECT id, created_at, channel, notification, email_message_id
FROM leads
ORDER BY created_at DESC
LIMIT 20;
```

Add `contact` to the query only when you need retrieval in the private console. Keep exports outside public files and Git.

## 6. Isolate faults and maintain

| Observation | Action |
| --- | --- |
| D1 queries an all-zero ID | Replace the placeholder in the deployed Wrangler file. |
| Form stays at spam check | Confirm the widget hostname, site key and page callback. Check whether the browser sent the POST. |
| Browser sent POST and reports failure | Check the response code and Worker logs. Verify the secret name, Siteverify result and D1 binding. Keep credentials and contact details out of logs. |
| D1 shows `pending` after the window | Check the deployed UTC schedule, Worker logs and Email Service activity. Confirm sender domain and inbox status. |
| D1 shows `accepted` but inbox is empty | Use the message ID to check Email Service delivery and bounce status. Verify the inbox separately. |
| Email was accepted but D1 update failed | Check Email Service activity before replaying. A retry can repeat the digest. |

When you change the form payload, consent, database schema, deployment, sender binding or schedule, update this runbook, the affected starter files and acceptance checks in the same task. Record observed and unverified results in the site handoff.

[Wrangler migrations](https://developers.cloudflare.com/d1/reference/migrations/) · [Turnstile validation](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/) · [Email bindings](https://developers.cloudflare.com/email-service/configuration/send-bindings/) · [Cron triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/)
