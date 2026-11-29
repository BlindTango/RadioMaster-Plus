"""Accessible in-app user manual, quick-start guide, and release notes.

Each document uses the same keyboard-friendly topic list and read-only
content pane. Keeping the documentation in the installed application makes
the complete help system available offline and usable with a screen reader.
"""

from __future__ import annotations

import wx

from radiomaster.utils.accessibility import set_accessible_name
from radiomaster.ui.user_manual import (
    CATEGORY_ORDER as _CATEGORY_ORDER,
    TOPIC_CATEGORIES as _TOPIC_CATEGORIES,
    USER_MANUAL_TOPICS,
)


def _key(action: str) -> str:
    """A marker resolved from current configuration when a help window opens."""
    return f"{{shortcut:{action}}}"


def render_help_topics(topics: list[tuple[str, str]], config) -> list[tuple[str, str]]:
    """Resolve shortcut markers from the same catalogue used by MainWindow."""
    from radiomaster.ui.shortcut_editor import DEFAULT_SHORTCUTS, format_shortcut, load_shortcuts

    shortcuts = load_shortcuts(config) if config is not None else DEFAULT_SHORTCUTS

    def display(action: str) -> str:
        shortcut = shortcuts.get(action, {})
        value = format_shortcut(shortcut)
        if value == "Unassigned":
            return value
        return f"{value} ({'Global' if shortcut.get('global') else 'In app'})"

    panel_actions = (
        ("Radio", "panel_radio"), ("Podcasts", "panel_podcasts"),
        ("Audiobooks", "panel_audiobooks"), ("Media Player", "panel_media"),
        ("YouTube", "panel_youtube"), ("Downloads", "panel_downloads"),
        ("Scheduler", "panel_scheduler"),
    )
    panel_summary = "; ".join(f"{label}: {display(action)}" for label, action in panel_actions)
    reference = []
    previous_category = None
    for action, definition in DEFAULT_SHORTCUTS.items():
        category = definition["category"]
        if category != previous_category:
            reference.append(f"\n{category}")
            previous_category = category
        reference.append(f"{definition['description']}: {display(action)}")
    rendered = []
    for title, body in topics:
        body = body.replace("{panel_shortcuts}", panel_summary)
        body = body.replace("{shortcut_reference}", "\n".join(reference).strip())
        for action in shortcuts:
            body = body.replace(f"{{shortcut:{action}}}", display(action))
        rendered.append((title, body))
    return rendered

QUICK_START_TOPICS: list[tuple[str, str]] = [
    ("Install or Update in the Right Folder", (
        "Choose Full installation or Portable in Setup. Select Destination Location "
        "appears for new installations and updates: edit the folder path or use Browse. "
        "For a portable copy, select its existing application folder on the drive you "
        "use. Verify the destination on the final confirmation before installing.\n\n"
        "Help > Check for Updates opens Setup with the running copy's folder and "
        "portable mode preselected. You can still change the destination. When "
        "updating an older version, check for a remembered folder on another drive. "
        "After installing, launch the intended copy and check Help > About RadioMaster+."
    )),
    ("Five-Minute Quick Start", (
        "1. Use an assigned panel shortcut to choose a main tab: {panel_shortcuts}.\n"
        "2. On Radio, select a station and press Enter. On Podcasts or YouTube, "
        "search first, select a result, and press Enter.\n"
        f"3. Use {_key('play_pause')} to play or pause and {_key('stop')} to stop. Tab to the Now "
        "Playing controls for Volume, Rate, Pan, seeking, recording, and track "
        "navigation.\n"
        f"4. Press {_key('settings')} to review output device, downloads, recordings, network, "
        "accessibility, and update settings.\n"
        f"5. Press {_key('user_manual')} at any time for the complete User Manual."
    )),
    ("Play Internet Radio", (
        f"Press {_key('panel_radio')}. Tab to Search and type a station name, genre, country, or "
        "language, or choose a browsing section and group. Select a station in the results "
        "list and press Enter. Use the context menu to add it to Favorites or start "
        "recording. If a station will not play, use Tools > Station Health Check to scan "
        "for dead streams and hide them from browse lists."
    )),
    ("Recover a Dropped Radio Station", (
        "In Settings > Radio, enable Auto-reconnect on stream loss and choose "
        "the attempt limit and the wait before the first attempt; each further wait "
        "doubles, up to 30 seconds. A dropped or stalled live station is reopened "
        "automatically. Meanwhile the status bar says Reconnecting, with the station's "
        "name and attempt number; an error message appears only if every attempt "
        "fails. Stop, a new playback selection, or disabling "
        "auto-reconnect cancels pending retries. Paused items and finished podcast "
        "episodes or local files are not restarted.\n\n"
        "If recovery gives up, select the station and press Enter to try again, "
        "or try another station. The application log records disconnects, stalls, "
        "retry attempts, and retry limits for troubleshooting."
        " An initial stream-open failure stops after reporting the error; it does not "
        "keep reopening error dialogs. Dismiss the error and choose another station or "
        "try the same station again."
    )),
    ("Find a Stream on a Webpage", (
        "1. Open Radio > Add Custom Station and enter a Station Name.\n"
        "2. Paste the station's homepage or Listen Live address into Webpage URL.\n"
        "3. Choose Scan Webpage. The dialog remains usable while it checks listen links, "
        "embedded players, audio sources, and playlists. Stop Scan cancels the scan.\n"
        "4. Move through Found Streams to inspect the formats and addresses. "
        "Use Selected Stream fills Stream Address; Copy Stream URL copies the address "
        "without saving a station.\n"
        "5. Choose Save Station to add the stream under Custom Stations.\n\n"
        "If no stream is found or the scan limit is reached, try a more specific "
        "Listen Live page. Players requiring JavaScript execution or a sign-in may "
        "not expose a stream. Some addresses expire; scan again if a saved link stops working."
    )),
    ("What's New in Version 1.4.6", (
        "A station now keeps its own name while songs change. Before, the song title took the "
        "station's place in error messages, reconnect attempts and new history entries.\n\n"
        "While a dropped station is being reconnected, no error message interrupts you: the "
        "status bar says Reconnecting, with the station's name and the attempt number. The "
        "wait doubles after each attempt, up to 30 seconds, so a network or VPN that has "
        "dropped has time to return. One error appears only if every attempt fails. The "
        "setting is now called Wait before the first reconnect attempt."
    )),
    ("What's New in Version 1.4.5", (
        "Windows Defender flagged the 1.4.4 program file as Trojan:Win32/Bearfoos.A!ml, a "
        "machine-learning guess. The file was checked and no sign of a virus was found: its "
        "code matched the program's sources and the standard launcher. The program file now "
        "carries its product name, publisher and version, and the 1.4.5 build was scanned "
        "with Windows Defender before release. Nothing else in the program changed. If Defender "
        "removed your copy, install 1.4.5; you do not need to add a Defender exclusion."
    )),
    ("What's New in Version 1.4.4", (
        "Scheduling a recording no longer means typing a stream address. In Add Schedule, "
        "Use Now Playing takes the station, podcast episode or audiobook that is playing; "
        "Choose Station lists your favorites and custom stations and searches the whole "
        "station catalog; Choose Podcast Episode lets you pick one of your subscribed "
        "podcasts and then an episode. Each fills in the address, the source type and the "
        "title, and focus moves to Title so you can check it. A title you typed yourself is "
        "never replaced. A video, or a file on your computer, cannot be scheduled, and Use Now "
        "Playing says so."
    )),
    ("What's New in Version 1.4.3", (
        "The VPN feature has been removed. RadioMaster+ no longer connects, switches or "
        "disconnects a VPN, because reconnecting the last station at start-up could make the "
        "program freeze while it waited for the VPN. If a station only plays in its own country, "
        "connect your VPN yourself before choosing it. A station that refuses you because of your "
        "region still says so, and the Station Health Check still separates those from dead "
        "streams.\n\n"
        "Settings > Network > Identify as lets you present as RadioMaster+ (the default), "
        "Chrome, Firefox or a custom user agent, and it applies to radio audio too.\n\n"
        "Add Custom Station has two tools: Find with Browser, for pages whose player only starts "
        "when you press Play (it uses a temporary, muted Chrome or Edge window with none of your "
        "logins), and Look Up in Directory, which checks the station catalog stored on your "
        "computer for the website. Radio Garden station pages are recognised, and a custom "
        "station can record its country."
    )),
    ("What's New in Version 1.3.5", (
        "YouTube videos that stop part-way because the connection dropped now resume by "
        "themselves from about two seconds before the drop. RadioMaster+ looks up a fresh "
        "stream and carries on, up to five times; after that the status bar suggests "
        "checking your connection or choosing a lower YouTube video quality in Settings > "
        "Playback. Closing the video window never triggers a resume.\n\n"
        "The 1080p, 720p, 480p and 360p quality choices now prefer H.264 video where YouTube "
        "offers it. The player decodes the newer AV1 format in software and, at 1080p60, "
        "dropped about two thirds of the frames; H.264 plays smoothly. Best available still "
        "uses whatever YouTube rates highest."
    )),
    ("What's New in Version 1.3.4", (
        "The YouTube results list now has a context menu (right-click, Shift+F10 or the "
        "Applications key): Play, Download Video, Download Audio Only, Download All Videos "
        "from Channel, Load More Videos and Subscribe to Channel. Download All Videos from "
        "Channel lists every upload, tells you how many it found, and asks whether to queue "
        "them as video, as audio only, or not at all.\n\n"
        "After choosing Refresh Episodes from the Podcasts episode menu, keyboard focus now "
        "returns to the episode list with the same episode selected."
    )),
    ("What's New in Version 1.3.3", (
        "YouTube videos no longer stop part-way through. When YouTube dropped a long or "
        "idle connection the video used to end abruptly; RadioMaster+ now reconnects and "
        "carries on. Settings > Playback has a new YouTube video quality choice (Best "
        "available, 1080p, 720p, 480p or 360p; the default is 1080p), because the very best "
        "quality can be 4K and too heavy for many connections. If a video still stalls, "
        "choose a lower quality.\n\n"
        "The window no longer freezes while playing radio. Changing volume, pan, speed or "
        "effects, or pressing Stop, while a station is still connecting now responds "
        "immediately. If the window ever stops responding for two seconds, RadioMaster+ "
        "writes ui-stalls.log in its logs folder naming the cause; send that file if you "
        "report a freeze.\n\n"
        "When a YouTube video cannot be played, the status bar and error message now say "
        "why (for example, a private video) instead of a generic message."
    )),
    ("What's New in Version 1.3.2", (
        "YouTube subscriptions now open the intended channel's videos reliably. Select "
        "a channel in My Channels, then press Enter or choose View Videos to move to its "
        "videos. Load More Videos appends older uploads in batches of 100.\n\n"
        "Channel loading runs in the background. Rapid selection changes are combined, "
        "and late responses cannot replace a newer selection or search. Failed loads "
        "report an error and can be retried. Fractional video durations no longer "
        "interrupt the list while it is being filled."
    )),
    ("What's New in Version 1.3.1", (
        "Add Custom Station can now scan a webpage for audio streams. Enter a Webpage URL, "
        "choose Scan Webpage, then copy a result or use it as the station's Stream Address. "
        "Scanning runs in the background and can be stopped without waiting for the network.\n\n"
        "UNISA Radio and other iono.fm /s/ player links resolve to audio before BASS opens them. "
        "Stream errors retain their original code, and an initial open failure no longer "
        "starts repeated automatic retries or stacks playback error dialogs."
    )),
    ("What's New in Version 1.3.0", (
        "Crossfade now overlaps local playlist tracks: set Crossfade Duration in "
        "Settings > Playback and the next track fades in as the current one fades out.\n\n"
        "Audiobooks: DAISY books play each chapter from its own audio and start point and "
        "show the chapter text. Go to Page, Previous Page and Next Page move by printed page "
        "number. Bookmarks lists your saved places with Go To. Read with TTS highlights the "
        "sentence being spoken, and a second voice engine (Windows OneCore voices) is available.\n\n"
        "The interface is now available in Spanish, French, German, Italian, Portuguese, "
        "Russian, Japanese and Chinese: choose a language in Settings > General and restart.\n\n"
        "Also new: working End of Track and End of Playlist sleep timer modes, playlists saved "
        "and opened as M3U/M3U8/PLS, playing media from inside ZIP archives, uploading "
        "subscriptions to gpodder.net, and optional Genius and Musixmatch lyrics keys."
    )),
    ("What's New in Version 1.2.3", (
        "The seek slider now works for media files and active live time-shift buffers. "
        "Tab to Playback Position below the time display. Left/Right move one second; "
        "Page Up/Page Down move ten seconds; Home/End jump to the start/end. "
        "Dragging seeks when you release the slider.\n\n"
        "During live time-shift playback the slider is named Time-shift Position. "
        "It covers the growing recorded buffer; End returns to live playback, "
        "and the time display shows how far behind live you are."
    )),
    ("What's New in Version 1.2.2", (
        "Internet Archive: open Sources, choose Internet Archive, then press Enter "
        "on a collection, an item, and an audio file. Search results open items. "
        "Use Back and paging rows to browse. Check each item for usage terms.\n\n"
        "Podcast folders open with Enter; Back to Subscriptions returns to the root. "
        "Refresh Episodes closes its menu and restores focus to the list.\n\n"
        "Continue Listening resumes streamed podcasts, the last audiobook chapter, "
        "and local media from saved progress. Statistics include current listening. "
        "Search Lyrics in Song History opens the lyrics result."
    )),
    ("What's New in Version 1.2.1", (
        "Version 1.2.1 fixes the podcast speed shortcuts and restores each show's "
        "saved speed, including normal speed. The shortcuts apply only to the "
        "current podcast episode while playing or paused.\n\n"
        "Repeated Jump Back presses seek farther back once buffer playback starts. "
        "The first press needs time to collect audio; live playback continues if "
        "the buffer is too short. Switching stations cancels a pending jump.\n\n"
        "Continue Listening excludes items at or beyond their known duration and "
        "shows the feed's episode duration when available."
    )),
    ("Features Added in Version 1.2", (
        "Five feature areas from Quill Radio are now in RadioMaster+:\n\n"
        "1. Jump Back 15s and Jump Forward 15s on the transport bar let you "
        "rewind and catch up on a live station.\n"
        "2. Tools > Song History shows what played, with Copy and Search Lyrics.\n"
        "3. The Sources section adds SomaFM, ACB Media, and the Internet Archive.\n"
        "4. File > Continue Listening gathers every unfinished episode, audiobook, "
        "and file into one list.\n"
        "5. Podcast folders, unheard badges, and per-show speed (Ctrl+Shift+Up/Down).\n\n"
        "Also: Tools > Station Catalog Status, Tools > Listening Statistics, a "
        "first-run wizard, and a launch log that says why if the app cannot start."
    )),
    ("Check Station Availability", (
        "Open Tools > Station Health Check to scan the station catalogue for dead streams, "
        "name mismatches, unavailable websites, geographic restrictions, and format "
        "differences. Choose Start Scan and read the results. Hide Selected or Hide All "
        "Dead removes broken stations from browsing; Manage Hidden restores them. The "
        "scan runs in the background, avoids the station you are playing or recording, and "
        "keeps the interface responsive. Closing the dialog does not stop a running scan."
    )),
    ("Play Podcasts, Local Media, and Audiobooks", (
        f"Podcasts: press {_key('panel_podcasts')}, search or choose a subscription, select an episode, "
        "and press Enter. Typing in Podcast Search selects Directory automatically, "
        "including on your first search after opening the app; "
        "press Enter or Search to run the search. "
        f"Audiobooks: press {_key('panel_audiobooks')}, choose Browse Folder, select a "
        f"chapter, then press Enter. Read with TTS works for DAISY chapters containing text. "
        f"Local media: press {_key('open_file')} for a file "
        "or use File > Open Folder, then select a playlist item and press Enter."
    )),
    ("Use Pages and Bookmarks in an Audiobook", (
        f"Press {_key('panel_audiobooks')}, choose Browse Folder and pick a DAISY book. Select a "
        "chapter and press Enter to play it from its own start point; Chapter Text shows its words. "
        "Go to Page asks for a page number or label such as 12 or iv, and Previous Page and Next "
        "Page step through the book's pages. Add Bookmark saves the current spot; Bookmarks lists "
        "them, and Go To resumes there. Read with TTS highlights each sentence as it is spoken."
    )),
    ("Change the Interface Language", (
        f"Press {_key('settings')}, choose General, pick a Language, then OK and restart "
        "RadioMaster+. Menus, tabs, buttons and most dialogs appear in that language; status "
        "messages built while the program runs and this help stay in English. The translations "
        "are drafts, and other languages can be added as catalogue files."
    )),
    ("Seek Through Media and Time-Shift", (
        "Tab to Playback Position below the time display. Left/Right move one second; "
        "Page Up/Page Down move ten seconds; Home/End jump to the start/end. "
        "You can also drag the slider; playback seeks when you release it. "
        "For live radio, start Jump Back first. During buffer playback the slider "
        "is named Time-shift Position, spans the recorded audio, and End returns to live."
    )),
    ("Play YouTube", (
        f"Press {_key('panel_youtube')}, enter a search, choose Videos, Channels, or Playlists, and "
        "activate a result. RadioMaster+ resolves a playable stream and opens it "
        "without downloading the entire video first. "
        "Use Help > Update YouTube Library if extraction stops working."
    )),
    ("Browse Subscribed YouTube Channels", (
        "1. On YouTube, select a video or channel search result and choose Subscribe to Channel.\n"
        "2. In My Channels, select the saved channel. Its videos load in the background.\n"
        "3. Press Enter or choose View Videos to move focus to its videos. Select a video "
        "and press Enter to play it.\n"
        "4. Choose Load More Videos to append older uploads, 100 at a time. Continue until "
        "the status reports End of channel videos.\n\n"
        "View Videos refreshes from the beginning and retries an unsuccessful first load. "
        "If loading more fails, the videos already shown remain available; choose Load More "
        "Videos again to retry the same page. Saved channel IDs use the public uploads "
        "playlist, which can include Shorts and archived live uploads. Private, removed, "
        "or restricted videos may not be available. These are local RadioMaster+ subscriptions, "
        "not changes to your YouTube account."
    )),
    ("Download and Reuse Saved Files", (
        "In Podcasts, open the episodes context menu and choose Download or Download All. "
        "In YouTube, choose Download or Download Audio. "
        f"Open Downloads with {_key('panel_downloads')} to check progress and History. "
        "If History records a completed copy of the same source with matching format and quality "
        "and its file still exists, the request completes using that file without contacting the source. "
        "Changing the title or destination does not move or download that existing copy again. "
        "In Download History, press Shift+F10 or the Applications key and choose "
        "Retry all failed downloads to retry every failure, including older entries outside the display limit. "
        "In Active Downloads, use the context menu for Restart, Restart All, Remove, Remove All, "
        "and Stop Recording for a running radio recording. Restart resumes paused downloads "
        "within the simultaneous-download limit. Remove clears entries without cancelling transfers. "
        "Settings > Podcasts > Episodes to keep accepts -1 for unlimited retention. "
        "See the manual topic Reusing Completed Downloads for matching rules and limitations."
    )),
    ("Accessibility Essentials", (
        "Tab and Shift+Tab move between controls. Arrow keys move in lists and "
        "menus, Enter activates, Shift+F10 opens a context menu, and Escape backs "
        f"out. {_key('next_tab')} changes main tabs. Tools > Keyboard Shortcuts manages both "
        "in-app and optional global keys from one accessible list. "
        "Settings > Accessibility contains black-and-white high contrast, an "
        "OpenDyslexic font option, concise screen-reader status announcements, F6 and "
        "Shift+F6 region navigation, enhanced focus highlighting, and Reduce motion. "
        "The startup message uses native text without animation and remains available with Reduce motion enabled. "
        "Standard labels, Tab navigation, and native focus remain available "
        "regardless of those extra options."
    )),
]


RELEASE_NOTES_TOPICS: list[tuple[str, str]] = [
    ("Version 1.4.6", (
        "Radio: a song announced by a station no longer replaces the station's name. "
        "Reconnecting a dropped station is quiet (status bar only), waits longer each time "
        "(doubling, up to 30 seconds), and shows one error only if every attempt fails."
    )),
    ("Version 1.4.5", (
        "Packaging: the program file now carries Windows version details and is never "
        "compressed, after Windows Defender wrongly flagged the 1.4.4 program file. No change "
        "to how the program works."
    )),
    ("Version 1.4.4", (
        "Scheduler: Add Schedule can fill in the address, source type and title from what is "
        "playing now (Use Now Playing), from a station (Choose Station: favorites, custom "
        "stations and a catalog search) or from a subscribed podcast's episode (Choose "
        "Podcast Episode), instead of typing the URL."
    )),
    ("Version 1.4.3", (
        "Removed Regional routing, Verify with VPN and the (requires VPN) label: the program no longer deals with a VPN. "
        "Reconnecting the last station at start-up could freeze it while it waited for the VPN. "
        "Connect your VPN yourself when a station needs one. Kept: the explanatory message "
        "when a station refuses you because of your region, the Health Check's Blocked in "
        "region class (not counted as dead), Identify as (Chrome, "
        "Firefox or custom, now applied to radio audio), Find with Browser, Look Up in "
        "Directory, Radio Garden links, and a country for custom stations."
    )),
    ("Version 1.4.2", (
        "Regional routing (since removed in 1.4.3): kept the VPN connected while a routed "
        "station played; server list with Move Up and Move Down; Identify as now also applies "
        "to radio audio."
    )),
    ("Version 1.4.1", (
        "Regional routing (since removed in 1.4.3): tried the next server when a station failed "
        "to open or stayed at Buffering."
    )),
    ("Version 1.4.0", (
        "Regional routing and Verify with VPN (since removed in 1.4.3). Station Health Check: "
        "region blocks are no longer counted as dead streams or hidden with Hide All Dead, and "
        "HLS streams blocked behind an open playlist are detected. A refused station gets an "
        "explanatory message. Custom stations: Find with Browser, Look Up in Directory, Radio "
        "Garden links and an optional country."
    )),
    ("Version 1.3.5", (
        "YouTube: when the video source ends well before the video's length (the connection "
        "died), playback is resumed from about two seconds before the drop with a freshly "
        "resolved stream, up to five times per video. Closing the video window does not "
        "resume. The quality choices up to 1080p now prefer H.264 over AV1, which the "
        "player decodes in software and dropped most frames at 1080p60."
    )),
    ("Version 1.3.4", (
        "YouTube: the results list has a context menu with Play, Download Video, Download "
        "Audio Only, Download All Videos from Channel (lists every upload, confirms the "
        "count, then queues video or audio only), Load More Videos and Subscribe to "
        "Channel.\n\n"
        "Podcasts: after Refresh Episodes from the episode context menu, focus and "
        "selection are restored to the episode list."
    )),
    ("Version 1.3.3", (
        "YouTube: the program that combines a video's separate video and audio streams now "
        "reconnects when the server drops or resets a connection, so videos play to the end "
        "instead of stopping abruptly. A new Settings > Playback > YouTube video quality "
        "choice (Best available, 1080p, 720p, 480p, 360p; default 1080p) limits the "
        "resolution played, because uncapped 4K streams can be several hundred megabytes "
        "for ten minutes. Playback now keeps a usable stream even when yt-dlp prints "
        "warnings, finds streams nested in its results, and opens a channel or playlist "
        "instead of trying to play it. Failure reasons from yt-dlp are shown in the status "
        "bar and error dialog.\n\n"
        "Radio: volume, pan, speed, effects, Pause and Resume no longer wait behind a "
        "station that is still connecting; they wait at most a tenth of a second and are "
        "applied when the connection finishes. Stop abandons a stalled connection at once. "
        "The audio engine starts in the background at launch.\n\n"
        "Diagnostics: when the window stops responding for two seconds, every thread's "
        "stack is written to ui-stalls.log in the logs folder, once per freeze."
    )),
    ("Version 1.3.2", (
        "Fixed browsing subscribed YouTube channels. Selection and activation use the "
        "intended row; Enter or the new View Videos button opens its video list and moves "
        "focus there. The first video is selected when opening an already loaded channel.\n\n"
        "Load More Videos appends older uploads in batches of 100 instead of stopping at "
        "the most recent 30. Saved channel IDs use the public uploads playlist, which can "
        "include Shorts and archived live uploads. Duplicate videos are suppressed when "
        "pages overlap, and skipped unavailable items do not hide following pages.\n\n"
        "Channel loads run in the background. Rapid selections are combined, and old results "
        "cannot replace a newly selected channel, search, or playlist. Loading errors are "
        "distinguished from empty channels; failed loads can "
        "be retried without losing videos already displayed. Fractional durations are "
        "formatted safely. Interrupted pages retain partial results and can be retried "
        "with Load More Videos instead of incorrectly reporting the end of the channel.\n\n"
        "Updated the User Manual, Quick Start Guide, release history, and feature sign-off checklist."
    )),
    ("Version 1.3.1", (
        "Webpage stream finder: open Radio > Add Custom Station, enter a Webpage URL, "
        "and choose Scan Webpage. The finder checks listen links, embedded players, "
        "audio sources, player configurations, and M3U/PLS/ASX/HLS playlists. "
        "Use Selected Stream fills Stream Address, and Copy Stream URL copies a result "
        "without saving a station.\n\n"
        "Scans run on a worker thread, have time and link limits, and can be stopped. "
        "Closing the dialog cancels the scan and ignores late results. Controls have "
        "keyboard shortcuts and screen-reader names. Players requiring JavaScript execution "
        "or a sign-in may not expose a stream; some stream addresses expire.\n\n"
        "UNISA Radio and other iono.fm /s/ links resolve to audio before native playback. "
        "BASS failures retain the original error instead of reporting error 0, and the "
        "SSL fallback uses the correct error constant. Initial open failures stop retrying; "
        "playback errors cannot open nested modal dialogs. Reconnection still recovers "
        "a station that drops after successful playback.\n\n"
        "Updated the User Manual, Quick Start Guide, release history, and feature sign-off checklist."
    )),
    ("Version 1.3.0", (
        "Playback: crossfade between local playlist tracks now overlaps them for the chosen "
        "duration. Normalize audio measures local files in the background and adjusts their "
        "volume. Dynamic Range converts its dB threshold correctly, and the equalizer uses one "
        "filter per band. Echo In Gain and Gargle Depth remain unavailable on the BASS engine.\n\n"
        "Audiobooks: DAISY 2.02 and DAISY 3 books are now read through their navigation and SMIL "
        "files, so each chapter and page has its own audio, start point, text and duration. New: "
        "Go to Page, Previous/Next Page (assignable shortcuts), a Bookmarks list, chapter text with "
        "sentence highlighting, automatic advance to the next chapter, and the Windows OneCore "
        "voice engine.\n\n"
        "Interface: translations for Spanish, French, German, Italian, Portuguese, Russian, "
        "Japanese and Chinese (unreviewed drafts). Only languages that ship a translation are "
        "listed in Settings.\n\n"
        "Other: End of Track and End of Playlist sleep timer modes now work; Save Playlist and "
        "M3U/M3U8/PLS import; playback from ZIP archives; First/Previous/Next/Last on Media "
        "Player, Audiobooks and YouTube; global search for podcasts, YouTube, media and "
        "audiobooks; gpodder.net upload; Genius and Musixmatch lyrics keys; equalizer window "
        "presets persist; cancelling a preset edit restores the sound; the Download History "
        "limit skips zero.\n\n"
        "Fixed: the minimize-to-tray default, the BASS 'already initialized' error code, and "
        "intermittent test-setup failures."
    )),
    ("Version 1.2.3", (
        "Seek slider: media files now expose their actual audio duration, enabling "
        "the position slider. It supports one-second arrow steps, ten-second page "
        "steps, Home/End, and mouse dragging. Playback updates no longer move the "
        "thumb during a drag; seeking occurs on release.\n\n"
        "Live time-shift: the slider follows the growing recorded buffer and can "
        "seek into audio recorded after buffer playback began. End returns to live. "
        "Unbuffered live radio keeps seek controls disabled.\n\n"
        "Updated the User Manual and Quick Start Guide with seek controls and "
        "time-shift navigation."
    )),
    ("Version 1.2.2", (
        "Internet Archive now browses collections, items, and their actual audio files, "
        "including AAC. Search results open the item's file list. Failed sources can "
        "be retried, and late results preserve your selected row.\n\n"
        "Podcast folders open with Enter. Refresh Episodes closes its context menu "
        "and returns focus to the episode list. Unheard badges change on completion.\n\n"
        "Continue Listening saves progress for podcasts, audiobook chapters, and local "
        "media, ordered by latest listening. Undownloaded podcasts can resume online. "
        "Song History's Search Lyrics works, current listening is included in statistics, "
        "and catalog schedules use their actual calendar dates."
    )),
    ("Version 1.2.1", (
        "Podcast speed: the speed-up shortcut now supplies its adjustment correctly. "
        "Shows saved at 1.0 times return to normal speed after a faster show. "
        "Per-show shortcuts refuse to change an old episode after playback "
        "switches to another source or stops.\n\n"
        "Live time-shift: repeated Jump Back presses seek within the active buffer. "
        "Pending jumps cannot switch a newly selected station, and insufficient "
        "buffers leave live playback running. The buffer converts incoming audio "
        "to MP3 so AAC and other supported stream formats can be recorded.\n\n"
        "Continue Listening: completed items with known durations are excluded, "
        "and episode rows retain the duration provided by the feed.\n\n"
        "Help: the User Manual and Quick Start Guide explain the initial buffer "
        "delay, repeated jumps, per-show speed controls, and resume limitations."
    )),
    ("Version 1.2.0", (
        "Five feature areas borrowed from Quill Radio, the screen-reader-first "
        "internet radio player, are now in RadioMaster+.\n\n"
        "Reliability: a launch log records everything that happens before the "
        "main log begins. When startup fails, one message says why in words, "
        "where the log is, and where to report it. Running from inside a zip "
        "without extracting is detected and explained.\n\n"
        "Live time-shift: Jump Back 15s and Jump Forward 15s buttons on the "
        "transport bar let you rewind and catch up on a live station. The status "
        "bar says how far behind live you are and announces when you are caught up.\n\n"
        "Song History: Tools > Song History shows what played, newest first, with "
        "Copy and Search Lyrics on the context menu.\n\n"
        "Multi-source catalog: the Sources section adds SomaFM (listener-supported "
        "independent radio), ACB Media (the American Council of the Blind's ten "
        "live streams), and the Internet Archive (searchable public audio) alongside "
        "the Radio Browser catalog. Search fans out across all enabled sources; "
        "late arrivals append without moving your cursor.\n\n"
        "Continue Listening: File > Continue Listening gathers every unfinished "
        "podcast episode, audiobook, and local file into one list, newest first, "
        "with Resume and Forget This One on the context menu.\n\n"
        "Podcast folders and badges: organize subscriptions into folders from the "
        "context menu. Each show's row carries an '(N unheard)' badge. Mark All as "
        "Played marks every unheard episode at once. Per-show speed (Ctrl+Shift+Up "
        "and Down) remembers a playback speed for each show without touching the "
        "global rate slider.\n\n"
        "Catalog Status and Listening Statistics: Tools > Station Catalog Status "
        "shows how many stations are stored, when they were last updated, and the "
        "refresh schedule. Tools > Listening Statistics shows how long you have "
        "listened, counting only actual playing time.\n\n"
        "First-run wizard: a new copy shows arrow-through welcome pages; Skip "
        "leaves in one keystroke and never asks again."
    )),
    ("Version 1.1.103", (
        "Radio playback now honors Auto-reconnect on stream loss for the BASS "
        "audio engine. A disconnected stream or detected decoder stall triggers "
        "a fresh audio host after the configured interval, up to the configured "
        "attempt limit. Healthy playback restores the retry allowance.\n\n"
        "Pressing Stop, choosing another source, or disabling auto-reconnect "
        "cancels pending recovery. Paused playback and completed podcast episodes "
        "or local files do not restart automatically. Logs now record radio "
        "disconnects, stalls, recovery attempts, and exhausted retry limits. "
        "The help system explains the recovery settings and manual restart."
    )),
    ("Version 1.1.102", (
        "The installer always shows Select Destination Location, including during "
        "updates. You can edit the path or browse to another folder, and the final "
        "confirmation shows the selected destination.\n\n"
        "In-app updates pass the running copy's folder and portable mode to Setup. "
        "A portable copy moved to another drive no longer defaults to an older "
        "registered installation. The User Manual and Quick Start Guide explain "
        "how to verify or change the update folder."
    )),
    ("Version 1.1.101", (
        "Starting a radio station, podcast episode, or other item automatically "
        "replaces the current playback source. An unresponsive previous audio "
        "process no longer requires pressing Stop before playing another item. "
        "Activating a podcast episode plays the activated row, and delayed radio "
        "metadata cannot overwrite the next item's title.\n\n"
        "YouTube playback now streams video and audio as they arrive instead of "
        "waiting for a full download. The bundled JavaScript runtime is supplied "
        "to the YouTube library, and delayed YouTube results cannot interrupt a "
        "newer playback selection. The help system explains streaming and source switching."
    )),
    ("Version 1.1.100", (
        "Playback starts are processed one at a time so rapid station changes cannot "
        "launch competing audio processes. Failed audio-process startup now cleans up "
        "the child process. Station click tracking skips overlapping requests to reduce "
        "network pressure.\n\n"
        "Streams without ICY metadata framing, including HLS playlists, no longer "
        "trigger repeated metadata requests. A closed metadata connection is detected "
        "so the watcher can reconnect instead of spinning. The User Manual now explains "
        "missing track titles and station or podcast failures caused by DNS errors."
    )),
    ("Version 1.1.99", (
        "Podcast episode transitions now retire the previous audio monitor before "
        "releasing its stream. Cancelled playback requests cannot start an old episode "
        "over the next one.\n\n"
        "An unresponsive audio process is now terminated after a bounded wait, "
        "including when stopping or closing the application. Start playback again "
        "to create a fresh audio process. Stream opening allows up to 45 seconds; "
        "other audio commands allow up to 5 seconds."
    )),
    ("Version 1.1.98", (
        "Status-bar accessibility: playback time, buffering, source, and format "
        "remain readable without sending continuous native name-change events to NVDA. "
        "Download percentages update silently. When automatic announcements are enabled, "
        "brief bursts of main-status changes are combined into one announcement. "
        "Turn off Announce status changes to screen readers in Settings to disable these announcements; "
        "the status bar remains available to read on demand."
    )),
    ("Version 1.1.97", (
        "Selecting a subscribed channel in the YouTube panel's My Channels list now "
        "loads its most recent videos into the results list, matching how the Podcasts "
        "panel loads episodes when you select a subscription. Previously the videos "
        "appeared only after pressing Enter or double-clicking the channel. "
        "Updated the User Manual to document this behavior."
    )),
    ("Version 1.1.96", (
        "Fixed Directory category navigation on the first podcast search after startup. "
        "Typing or submitting a query now keeps the selected and focused category rows "
        "together on Directory, while keyboard input remains in Search. Moving into the "
        "category list after results arrive lands on Directory and preserves the results. "
        "Updated the User Manual and Quick Start guide."
    )),
    ("Version 1.1.95", (
        "Fixed the Applications/Menu key not opening the Podcasts list context menu. "
        "The Podcasts and Episodes lists now explicitly handle both the Applications "
        "key and Shift+F10, including when the lists are empty. Right-click remains "
        "available. Focus stays in the list when you dismiss the menu."
    )),
    ("Version 1.1.94", (
        "The Quick Start Guide adds a Check Station Availability topic and the Play Internet "
        "Radio topic now points to Station Health Check for dead-stream troubleshooting. "
        "The User Manual's Station Health topics clarify that hiding runs in the background "
        "and that closing the dialog does not stop a running scan.\n\n"
        "Updated the in-app Release Notes to include this version. No playback, settings, "
        "or shortcut behavior changed in this release."
    )),
    ("Version 1.1.93", (
        "Station Health Check handles large result lists with background filtering and "
        "saving, preserves the selected station during updates, and finishes queued saves "
        "when the dialog closes. Hide All Dead removes all recorded dead-station results "
        "from view. Late scan results do not bring hidden stations back; Manage Hidden "
        "restores them. Name and website failures are now saved correctly.\n\n"
        "Typing in the podcast Search field automatically selects Directory while keeping "
        "keyboard focus in the search field. Press Enter or Search to submit the query.\n\n"
        "Fixed a radio station download callback that could try to update the interface "
        "after application shutdown. Updated the User Manual and Quick Start guide."
    )),
    ("Version 1.1.92", (
        "Podcast management uses fewer Tab stops. In the Podcasts list, press Shift+F10 "
        "or the Applications key for Unsubscribe, Add RSS Feed, Import gpodder.net "
        "Subscriptions, Import OPML, and Export OPML. Their separate buttons have been removed. "
        "Import actions remain available when the list is empty; Unsubscribe requires a "
        "selected saved subscription. Subscribe is enabled only for a selected search result "
        "with a feed address that is not already subscribed.\n\n"
        "In the Episodes list context menu, choose Download or Download All for offline "
        "listening, or Refresh Episodes to fetch the latest episodes for the selected "
        "subscription. Refresh works even when no episodes are loaded and is disabled "
        "while that podcast is already refreshing. The Download Episode button has been removed."
    )),
    ("Version 1.1.91", (
        "Download History now provides Refresh in its context menu, including when "
        "no entry is selected or History is empty. Refresh reloads both download lists. "
        "Removed the separate Play Selected Download, Remove Selected Download From "
        "History, and Refresh buttons. Play and Remove remain in the context menu; "
        "Enter still plays a completed entry and Delete removes the selected entry. "
        "The User Manual explains the updated controls."
    )),
    ("Version 1.1.90", (
        "Fixed Restart skipping replacement downloads. Restart and the new Restart All "
        "resume paused downloads within the simultaneous-download limit. Old attempts "
        "cannot overwrite replacement progress. Older failed downloads now retry with "
        "fallback folders and valid format settings.\n\n"
        "Active Downloads adds Remove All and keeps Stop Recording and Remove in its "
        "context menu instead of separate buttons. Stop Recording is enabled only for "
        "a running radio recording. Remove All preserves live recordings and does not "
        "cancel background transfers or delete files. History removal retains the selected "
        "entry across refreshes and reports storage errors, including a full drive.\n\n"
        "Settings > Podcasts > Episodes to keep now accepts -1 for unlimited retention. "
        "The User Manual and Quick Start Guide explain these controls."
    )),
    ("Version 1.1.89", (
        "Downloads now check for a recorded completed copy before contacting the source. "
        "When the same source, format, quality, and audio/video choice match and the file still exists, "
        "the request moves to completed History using that file, including while offline. "
        "This applies to podcasts, YouTube, scheduled downloads, and retries. "
        "Missing, empty, or partial files are downloaded normally.\n\n"
        "The User Manual and Quick Start Guide now explain existing-file reuse, "
        "Retry all failed downloads, and the native startup window."
    )),
    ("Version 1.1.88", (
        "Download History now offers Retry all failed downloads in its context menu. "
        "This includes failures beyond the history display limit and preserves each download's settings.\n\n"
        "A native startup window now appears before the main application modules load and stays "
        "visible until the main window is ready. Its text is accessible to screen readers, "
        "uses system colours, and remains available with Reduce motion enabled."
    )),
    ("Version 1.1.87", (
        "Download All now prepares podcast downloads in the background so large "
        "episode lists do not freeze the window. The batch keeps the podcast and "
        "episodes you confirmed even if you switch podcasts while it runs. "
        "Progress appears in the status bar, and the completion message reports "
        "queued, skipped, and failed episodes. Repeated Download All commands "
        "cannot start another batch while one is still being prepared."
    )),
    ("Version 1.1.86", (
        "Selecting a saved podcast subscription now shows cached episodes immediately "
        "and refreshes its feed in the background to fetch the latest episodes. "
        "Playback progress and the selected episode are preserved. A slow response "
        "cannot replace the episode list after you switch podcasts. If a feed cannot "
        "be refreshed, saved episodes remain available and the status explains how "
        "to retry."
    )),
    ("Version 1.1.85", (
        "Importing an OPML file now subscribes to its feeds and loads their episodes "
        "in the background. Both import commands refresh the Subscriptions list. "
        "Subscribe is disabled for saved subscriptions. Re-import an existing OPML "
        "file to load missing episodes while keeping playback progress. Feeds that "
        "could not be loaded are reported so you can retry the import."
    )),
    ("Version 1.1.84", (
        "The About dialog now includes the GPL version 2 or later license notice, "
        "credit to Un4seen Developments for BASS, and copyright for Deenadayalan "
        "Moodley, 2026. Use Copy version (Alt+C) to copy the version number. "
        "The dialog supports keyboard navigation and selectable, read-only text."
    )),
    ("Version 1.1.83", (
        "Removed the backup PyAV/sounddevice audio engine. Un4seen BASS remains "
        "the audio playback engine, with its existing controls and effects. "
        "If BASS cannot start, playback reports an error instead of selecting "
        "another audio engine. FFplay remains available for video playback. "
        "The User Manual includes guidance for BASS startup problems."
    )),
    ("Version 1.1.82", (
        "Fixed User Manual tree items announcing the generic Help Topics name. "
        "Category and topic items now use their native accessible names, so "
        "screen readers can announce the actual category or topic title. "
        "The accessibility naming helper now limits custom names to the control "
        "itself and preserves native names for child items."
    )),
    ("Version 1.1.81", (
        "Settings now includes an Audiobooks category with Windows SAPI 5 engine "
        "and installed voice selection, speech rate, volume, and voice preview. "
        "Apply or OK saves these choices for the next Read with TTS. The Audiobooks "
        "panel also provides Stop TTS. Speech completion is monitored on the UI "
        "thread for reliable SAPI operation.\n\n"
        "The User Manual has been rewritten into 15 categories covering panels, "
        "playback, effects, tools, settings, and accessibility. It includes the "
        "new Audiobooks settings and a shortcut reference based on current commands."
    )),
    ("Version 1.1.80", (
        "The User Manual's topic list is now a tree: Getting Started, Tabs and "
        "Panels, Playback and Effects, Tools, Settings and Accessibility, and "
        "System and Maintenance appear as expandable branches with the "
        "individual topics as their children, so related topics sit together "
        "instead of one long flat list. The Quick Start Guide and Release Notes "
        "keep their flat lists. Arrows walk the tree, Right or Enter expands a "
        "branch, and selecting a topic shows its content as before.\n\n"
        "Download History on the Downloads tab now honors a configurable entry "
        "count: Settings > Downloads adds Download History entries to show, "
        "which accepts -1 for unlimited. The previous fixed 50-entry cap hid "
        "older downloads with no way to see them."
    )),
    ("Version 1.1.79", (
        "Fixed the Station Health Check freezing the interface during a scan. "
        "The results list now appends only newly found problem stations instead "
        "of rebuilding the entire list every half second, and the dialog's "
        "catalog lookups (opening the dialog, starting a scan, hiding all dead "
        "stations, and playing a result) moved off the interface thread. A scan "
        "over a large catalog now leaves the interface fully responsive."
    )),
    ("Version 1.1.78", (
        "The Podcasts settings' Episodes to download per podcast now accepts -1 "
        "for unlimited: every pending episode of each podcast gets queued for "
        "auto-download instead of only the newest few. The spinner's label and "
        "accessible name document the -1 value."
    )),
    ("Version 1.1.77", (
        "Added Tools > Station Health Check: a background scan of the entire station "
        "catalog that reports dead streams, station names that differ from the "
        "stream's own metadata, websites that no longer resolve, geo-blocked stations "
        "with their home country, and streams whose actual codec, sample rate, "
        "channels, or bitrate differ from the database's claims. Broken stations can "
        "be hidden from all browse lists (reversible via Manage Hidden, and hiding "
        "survives catalog updates). The scan never probes the station you are "
        "listening to or recording, pauses while playback is buffering, and keeps "
        "running if you close its dialog.\n\n"
        "Podcast directory searches now return every result the directories provide "
        "(up to 200 per directory instead of 25), and YouTube searches return up to "
        "100 results for videos, channels, and playlists instead of 20. Stream open "
        "failures now explain themselves in plain language instead of a raw BASS "
        "error number."
    )),
    ("Version 1.1.76", (
        "Effect parameter sliders now update the active BASS effect in real time for "
        "chorus, echo, flanger, gargle, compressor, and distortion, not just reverb -- "
        "so dragging a slider while creating or editing a preset is audible "
        "immediately. The Downloads tab's Download History context menu gained a "
        "Remove All action that clears every completed and failed entry at once "
        "after confirmation, without deleting the downloaded files or touching "
        "active downloads."
    )),
    ("Version 1.1.75", (
        "Disabled playback rate controls on the Radio tab, including its context menu "
        "and rate shortcuts. Reverb preset changes now update the active BASS effect "
        "without toggling it off and on. The status bar shows station-reported codec "
        "and bitrate while detecting the stream format, retains those details if "
        "detection fails, and includes every field when read by a screen reader."
    )),
    ("Version 1.1.74", (
        "Migrated radio, podcasts, audiobooks, downloads, and local audio to an "
        "isolated BASS playback process. This replaces the previous audio engine for "
        "normal playback, improves buffering resilience, and prevents native decoder "
        "failures from terminating the main interface. Video pictures continue to use "
        "ffplay because BASS is audio-only.\n\n"
        "Connected BASS volume, pan, seeking, duration, completion, playback rate, pitch, "
        "ReplayGain, equalization, compression, echo, reverb, chorus, distortion, flanger, "
        "and gargle controls. Live radio remains non-seekable while podcasts, audiobooks, "
        "downloads, and local media use the seekable BASS path.\n\n"
        "RadioMaster+ is now licensed under GPL-2.0-or-later. The adapted FreeRadio BASS "
        "host retains attribution, and bundled Un4seen BASS binaries retain their separate "
        "free non-commercial-use terms."
    )),
    ("Version 1.1.73", (
        "Restored the proven v1.1.70 live-stream output-device and buffering policy, "
        "fixing recurring radio and YouTube audio breakups introduced in v1.1.72 while "
        "retaining the native PortAudio shutdown and crash protection.\n\n"
        "Implemented the parked accessibility options as working enhancements: concise "
        "screen-reader status announcements, F6 and Shift+F6 navigation between major "
        "regions, high-contrast focus highlighting, and a reduced-motion startup option.\n\n"
        "The shared content pane now shows readable podcast episode notes and YouTube "
        "video information, including descriptions and available metadata. Podcast RSS "
        "content:encoded notes are retained for newly imported episodes.\n\n"
        "Improved launch time by avoiding a duplicate station-catalog rebuild, and made "
        "Advanced settings apply YouTube-library auto-update changes immediately."
    )),
    ("Version 1.1.72", (
        "Stabilized radio and YouTube audio on bursty network streams with a larger "
        "decode-ahead queue, a two-second startup cushion, and a four-second recovery "
        "cushion after a real underrun. Audio underruns and output-device status faults "
        "are now recorded safely outside the real-time callback.\n\n"
        "Fixed a lyrics-request storm that could start duplicate network workers every "
        "time playback recovered from buffering. Stale results are now ignored when a "
        "track changes or stops.\n\n"
        "Fixed a confirmed native heap-corruption crash in audio shutdown by serializing "
        "PortAudio stream creation and destruction, preventing double-close races and "
        "overlapping callbacks. System Default now prefers Windows shared WASAPI instead "
        "of the legacy MME output path when available.\n\n"
        "Simplified Accessibility settings to functional visual preferences: high contrast "
        "and OpenDyslexic. Screen-reader support, full keyboard navigation, and native focus "
        "indicators remain always enabled throughout the application."
    )),
    ("Version 1.1.71", (
        "Completed the Podcasts, Downloads, Recordings, and Network settings wiring. "
        "Saved choices now reach their live services, dependent controls accurately follow "
        "their parent options, and controls have clear accessible names and behavior.\n\n"
        "Recording can preserve the source stream's actual format and bitrate, split tracks, "
        "and optionally discard likely advertisement segments at or below a configurable "
        "duration. Manual recordings now appear in Downloads, finalize cleanly during shutdown, "
        "and refresh completed tracks without waiting for a later poll.\n\n"
        "Proxy, timeout, and custom User-Agent settings now apply consistently to station and "
        "podcast APIs, playback, metadata, YouTube, downloads, updates, stream probing, and "
        "FFmpeg recording. Proxy URLs are normalized safely, and a blank User-Agent uses the "
        "current application version. Recording and wxPython shutdown tests are now isolated "
        "from background stream connections and late event-loop callbacks."
    )),
    ("Version 1.1.70", (
        "Completed the Playback settings wiring. Output device, crossfade, gapless playback, "
        "ReplayGain, normalization, position memory, and AcoustID configuration now have "
        "explicit defaults and connected runtime behavior. Playlist crossfades now begin "
        "before the outgoing track ends, gapless playback takes precedence when selected, "
        "and the AcoustID key link is actionable and accessible.\n\n"
        "Completed the Radio settings wiring. Country and duplicate filtering, automatic "
        "reconnection, reconnect limits, last-station playback, scheduled station updates, "
        "and manual updates are connected to their live consumers. Reconnect detail controls "
        "now follow the main toggle, invalid saved selections recover safely, and unexpected "
        "manual-update errors no longer leave the Update Now button disabled."
    )),
    ("Version 1.1.69", (
        "Removed the redundant, unlabeled Default Volume slider from Settings > Playback; "
        "the accessible transport-bar volume control remains the single persistent volume "
        "setting.\n\n"
        "Completed the General settings wiring. Language restart behavior is now explicit, "
        "themes list only real built-in and custom choices and apply immediately, Font Size "
        "and the combo boxes have accessible names, the tray-notification option is accurately "
        "described, and Apply now takes effect without closing the dialog.\n\n"
        "Fixed configuration instances sharing nested defaults and automatically migrated "
        "legacy language names such as English to ISO codes such as en."
    )),
    ("Version 1.1.68", (
        "Improved video-backend test isolation by making simulated ffplay processes "
        "match the real process interface and preventing unrelated Windows audio-session "
        "work during process-exit and stream-rejection tests. This removes background "
        "thread warnings and strengthens release verification without changing playback "
        "behavior."
    )),
    ("Version 1.1.67", (
        "Improved radio and YouTube audio stability on connections with packet-arrival "
        "jitter. Live playback now builds a decode-ahead cushion before starting and "
        "rebuilds it after an underrun instead of repeatedly alternating short audio "
        "fragments with silence.\n\n"
        "The transport state now reports buffering while that cushion is restored. "
        "Streams whose servers terminate the connection prematurely may still require "
        "automatic reconnection or selecting another source."
    )),
    ("Version 1.1.66", (
        "Streamlined the Scheduler panel by removing its redundant date and time "
        "controls; scheduling details remain in the Add and Edit dialogs.\n\n"
        "Removed redundant Play buttons from Audiobooks and Media Player. Press "
        "Enter or double-click a chapter or playlist item to start it, then use "
        "the shared transport controls. Audiobooks now has a Browse File button "
        "for loading an individual media file.\n\n"
        "Fixed File > Open Folder in Media Player so supported files, including "
        "files in subfolders, appear in the playlist and are ready for playback."
    )),
    ("Version 1.1.65", (
        "Replaced the Scheduler panel's inaccessible calendar grid with labeled "
        "native date and time pickers. The selected values now prefill new "
        "schedules, which default five minutes ahead, and enabled schedules "
        "cannot be saved with a start time in the past.\n\n"
        "Fixed the Keyboard Shortcuts assignment dialog leaving its Create or "
        "Save button disabled after entering a new binding. The action remains "
        "available and now presents a clear validation message with focus "
        "returned to the field that needs correction."
    )),
    ("Version 1.1.64", (
        "Fixed portable installations losing their configured downloads, "
        "recordings, and podcast folders when a removable drive receives a "
        "different drive letter. Application-owned locations are now stored "
        "relative to the RadioMaster+ folder and resolved against its current "
        "location at runtime.\n\n"
        "Existing absolute portable paths are migrated automatically, including "
        "completed-download file locations and retry folders, while deliberately "
        "selected folders outside RadioMaster+ remain absolute."
    )),
    ("Version 1.1.63", (
        "Expanded the Keyboard Shortcuts main-key catalogue with multimedia "
        "playback and volume keys, browser controls, application-launch keys, "
        "F1 through F24, lock/state keys, extended numpad navigation, context-menu "
        "and other wxPython-representable special keys.\n\n"
        "The new keys work with both in-app accelerators and supported Windows "
        "global assignments. The assignment dialog now explains that Fn is "
        "processed by keyboard firmware and cannot be detected as a standalone "
        "modifier; users should select the resulting media or function key instead."
    )),
    ("Version 1.1.62", (
        "Redesigned Keyboard Shortcuts as an accessible, searchable CRUD manager "
        "covering menus, panels, effects, and playback controls. Added explicit "
        "main-key and left/right modifier selection, duplicate prevention, and "
        "immediate application of saved assignments.\n\n"
        "Consolidated global hotkeys into the same editor with a per-assignment "
        "Global shortcut checkbox, scope column, Windows-key support for global "
        "assignments, and one authoritative command catalogue.\n\n"
        "The User Manual and Quick Start Guide now resolve every documented "
        "shortcut dynamically, including its Global or In-app scope, so help "
        "always reflects the current saved configuration."
    )),
    ("Version 1.1.61", (
        "Added a comprehensive offline User Manual covering every main tab, menus, "
        "playback, effects, recording, downloads, lyrics, track tools, settings, "
        "shortcuts, accessibility, storage, updates, and troubleshooting.\n\n"
        "Added dedicated Quick Start Guide and bundled Release Notes views. "
        "Reorganized Help so User Manual is first, Check for Updates is second-last, "
        "and About RadioMaster+ is last. The topic-list and read-only content design "
        "remains fully keyboard and screen-reader accessible."
    )),
    ("Version 1.1.60", (
        "YouTube playback now prioritizes the best available separate video and "
        "audio streams, merges them without re-encoding, and downloads four media "
        "fragments concurrently while preparing playback. The previous combined "
        "stream remains as a fallback. Large and 4K videos may therefore take "
        "longer to start but play at substantially better source quality.\n\n"
        "This release also adds a regression test for adaptive format selection."
    )),
    ("Version 1.1.59", (
        "Fixed search-result activation so Enter and double-click play the row the "
        "user actually activated. Removed the redundant second video window; FFplay "
        "now provides the single playback window."
    )),
    ("Version 1.1.58", (
        "Removed obsolete playback-controls and playlist-widget implementations "
        "that were no longer used by the application."
    )),
    ("Version 1.1.57", (
        "Updated yt-dlp, added reliable temporary-file playback fallback for split "
        "video/audio streams, and added manual and scheduled YouTube library updates."
    )),
]


class HelpDialog(wx.Dialog):
    """Topic tree + read-only content pane.

    The topic list is a wx.TreeCtrl: categories (Getting Started, Tabs
    and Panels, ...) as expandable branches with the individual topics
    as their children -- a flat list made every topic sit at the same
    level with no structure to navigate by, which for a screen-reader
    user meant arrowing through 30+ unrelated titles to find one
    section. The tree keeps the same keyboard model (arrows walk it,
    Enter expands/collapses a branch or opens a topic) and adds
    Left/Right to collapse/expand, with the accessible name unchanged.
    """

    def __init__(self, parent: wx.Window, *, title: str = "RadioMaster+ User Manual",
                 topics: list[tuple[str, str]] | None = None, config=None) -> None:
        super().__init__(parent, title=title,
                          size=(780, 520), style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)
        source_topics = topics if topics is not None else USER_MANUAL_TOPICS
        active_config = config if config is not None else getattr(parent, "_config", None)
        self._topics = render_help_topics(source_topics, active_config)

        topics_label = wx.StaticText(self, label="&Topics:")
        # TR_HIDE_ROOT + a single invisible root item: the categories
        # appear as top-level branches without an artificial "All" node
        # above them. TR_TWIST_BUTTONS adds the +/- glyphs sighted users
        # expect; keyboard users expand with Right/Enter.
        self.topic_tree = wx.TreeCtrl(
            self, style=wx.TR_HIDE_ROOT | wx.TR_TWIST_BUTTONS
            | wx.TR_LINES_AT_ROOT | wx.TR_SINGLE,
        )
        set_accessible_name(self.topic_tree, "Help Topics")
        self._build_tree()

        content_label = wx.StaticText(self, label="Content:")
        self.content = wx.TextCtrl(
            self, style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_BESTWRAP,
        )
        set_accessible_name(self.content, "Help Content")

        close_btn = wx.Button(self, wx.ID_OK, label="&Close")

        left = wx.BoxSizer(wx.VERTICAL)
        left.Add(topics_label, 0, wx.BOTTOM, 4)
        left.Add(self.topic_tree, 1, wx.EXPAND)

        right = wx.BoxSizer(wx.VERTICAL)
        right.Add(content_label, 0, wx.BOTTOM, 4)
        right.Add(self.content, 1, wx.EXPAND)

        body = wx.BoxSizer(wx.HORIZONTAL)
        body.Add(left, 0, wx.EXPAND | wx.ALL, 10)
        body.Add(right, 1, wx.EXPAND | wx.TOP | wx.BOTTOM | wx.RIGHT, 10)

        outer = wx.BoxSizer(wx.VERTICAL)
        outer.Add(body, 1, wx.EXPAND)
        outer.Add(close_btn, 0, wx.ALIGN_CENTER | wx.BOTTOM, 10)
        self.SetSizer(outer)

        self.topic_tree.Bind(wx.EVT_TREE_SEL_CHANGED, self._on_topic_selected)
        close_btn.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_OK))

        # Select the first topic so the content pane starts populated,
        # exactly like the old list did with its SetSelection(0) --
        # walking down from the root finds the first topic-bearing item
        # in either tree shape (categorized or flat fallback).
        item = self.topic_tree.GetFirstChild(self._root)[0]
        while item.IsOk() and self.topic_tree.GetItemData(item) is None:
            item = self.topic_tree.GetFirstChild(item)[0]
        if item.IsOk():
            self.topic_tree.SelectItem(item)
        # A plain SetFocus() here gets overridden once ShowModal() gives the
        # default (Close) button initial focus -- EVT_INIT_DIALOG fires
        # after that, so setting focus there sticks.
        self.Bind(wx.EVT_INIT_DIALOG, self._on_init_dialog)

    def _build_tree(self) -> None:
        """Group the flat topic list into category branches. Topics are
        stored in tree item data as their index into self._topics, so
        selection maps straight back to the content.

        When every topic maps to the same category (Quick Start's five
        topics, Release Notes' version entries -- neither has a
        meaningful grouping), the category layer is skipped and topics
        sit at the top level, exactly like the old flat list."""
        self._root = self.topic_tree.AddRoot("Topics")
        categories_used = {
            _TOPIC_CATEGORIES.get(topic_title, "General")
            for topic_title, _body in self._topics
        }
        if len(categories_used) <= 1:
            for index, (topic_title, _body) in enumerate(self._topics):
                self.topic_tree.AppendItem(self._root, topic_title, data=index)
            return
        # category name -> tree item, created lazily in _CATEGORY_ORDER
        # so the tree shows the intended order, not insertion order.
        category_items: dict[str, wx.TreeItemId] = {}
        for category in _CATEGORY_ORDER:
            if category in categories_used:
                category_items[category] = self.topic_tree.AppendItem(
                    self._root, category,
                )
        for index, (topic_title, _body) in enumerate(self._topics):
            category = _TOPIC_CATEGORIES.get(topic_title, "General")
            item = category_items.get(category)
            if item is None:
                # A category not in _CATEGORY_ORDER (shouldn't happen,
                # but a new topic must never silently vanish).
                item = self.topic_tree.AppendItem(self._root, category)
                category_items[category] = item
            self.topic_tree.AppendItem(item, topic_title, data=index)
        # Expand everything: the whole point is seeing the structure,
        # and collapsed branches hide topics from arrow-key navigation
        # until expanded (a screen-reader user shouldn't have to guess
        # a branch needs opening).
        for category_item in category_items.values():
            self.topic_tree.Expand(category_item)

    def _on_init_dialog(self, event: wx.InitDialogEvent) -> None:
        event.Skip()
        self.topic_tree.SetFocus()

    def _on_topic_selected(self, event: wx.TreeEvent) -> None:
        # The tree fires SEL_CHANGED during Destroy() teardown (the
        # selection is cleared) -- by then the C++ peer is gone and any
        # query on it raises. Skip events once the tree is dead.
        if not self.topic_tree:
            event.Skip()
            return
        item = event.GetItem()
        if not item.IsOk():
            return
        data = self.topic_tree.GetItemData(item)
        if data is not None:
            self._show_topic(data)
        else:
            category = self.topic_tree.GetItemText(item)
            titles = []
            child, cookie = self.topic_tree.GetFirstChild(item)
            while child.IsOk():
                titles.append(self.topic_tree.GetItemText(child))
                child, cookie = self.topic_tree.GetNextChild(item, cookie)
            self.content.ChangeValue(
                f"{category}\n\nTopics in this category:\n\n"
                + "\n".join(titles)
                + "\n\nUse Right to expand this category, then select a topic to read it."
            )

    def _show_topic(self, index: int) -> None:
        if 0 <= index < len(self._topics):
            title, body = self._topics[index]
            self.content.ChangeValue(f"{title}\n\n{body}")
