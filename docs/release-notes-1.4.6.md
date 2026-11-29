# RadioMaster+ 1.4.6

Fixes for what happens when a radio station drops out.

## The station keeps its own name
When a station announced a new song, the song title replaced the station's name. Error messages and reconnect attempts then named the song (for example "BASS could not play 'AFRICAN DREAM'" while listening to 702 Johannesburg), and history entries were saved under it. The song is now kept separately and is still used to search for lyrics. History entries already saved under a song title are not changed.

## Quieter, more patient reconnecting
With Auto-reconnect on stream loss turned on, when a playing station drops:
- No error message appears while attempts remain. The status bar says, for example, "Reconnecting to 702 Johannesburg (attempt 2 of 5)".
- The wait doubles after each attempt, up to 30 seconds (or your chosen first wait, if longer). With the default settings the waits are 2, 4, 8, 16 and 30 seconds, plus the time each connection attempt takes, so a network or VPN that has dropped has time to come back.
- If every attempt fails, one message names the station, the number of attempts and the last error.
- The setting is now called "Wait before the first reconnect attempt (seconds, doubling up to 30)". Your saved value is kept.

Unchanged: a station that fails when you first choose it is reported at once, and so is a dropout when auto-reconnect is off. Stop, or choosing something else, cancels reconnecting.

## Also included
- The bundled yt-dlp is 2026.11.23 (matches the fingerprint of the official yt-dlp release).

## Known limits
- Tested with a simulated audio engine, not with a real network or VPN dropout.
- It is not confirmed whether a screen reader announces the Reconnecting status on its own.
- The program is not code-signed.
