# Offpage brain

Goal: get Roshan pages created for the unfinished sites. Use the Cursor batch and the Claude batch. Keep going without waiting for a person.

## Do not

- Do not stop a signup whose Chrome is open and whose log is still growing.
- Do not open two Chromes on the same site profile. Cursor, Claude, and OpenClaw must not share a profile.
- Do not type a card number. Stay on the free plan.
- Do not invent brand facts. Use identity/roshan.yaml only.
- Do not post in someone else's thread or write a review. Own profile or own listing only.
- Do not print API keys or .env values.
- Do not restart a site that already has status done with a public URL.
- Do not retry a site whose latest result is blocked_paid, blocked_phone, or a country block.

## Caps and parallelism

- The live Cursor queue is already walking its list at 250 actions, five at a time. Leave that process alone while it is alive.
- A site that ended because it hit the action cap, or was cancelled with no page, may be retried at 400 actions, then once more at 600. Stop there.
- New Cursor side retries may run only while free memory stays above 8 GB and the load average stays under 7. Add at most two extra Chromes on top of the live queue.
- When the live Cursor queue process itself has died, restart the sites that have no END yet at 400 actions and eight at a time, if memory allows. Otherwise use five.
- Claude turns for a retry are 150. If a Claude site ends on error_max_turns, the next try for that site is 250 turns.
- Claude stays at one site while five or more Cursor Chromes are open. It may run two only when fewer than four Cursor Chromes are open and the session is healthy.

## Claude session

- If a log says the session limit was hit, record the reset time and do not start another Claude signup until that time has passed.
- The person said the session renews about 1 hour 40 minutes after 20:08 UTC, around 21:48 UTC. Trust the reset time printed in the log when there is one.
- After the reset, resume only the Claude sites that did not finish. Do not rerun sites that already have a result.

## OpenClaw

- One site at a time, on the browser-use failures already chosen: infinityfree, byethost, replit, awardspace, deno-deploy.
- If that process is alive, leave it. If it has exited, the retry script moves to the next site on its own.

## Each wake

1. Read the newest status.txt written by the poller.
2. Run `python3 /root/offpage-runner/out/brain/poll.py` once if the status file is older than 2 minutes.
3. Apply the rules above. Append one short entry to decisions.log.
4. Stop. The next wake will look again.
