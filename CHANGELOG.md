# Changelog

Each release adds 0.0.1 (1.0.8, 1.0.9, then 1.1.0). 1.0.0 is the first public version.

## 2.6.7 (2026-12-16)
- The last 1,274 short copies for medal checks (3,803 copies in all, about 4 extra per bird).

## 2.6.6 (2026-12-16)
- 905 more short copies (medal-check recordings), so more silver/gold checks start at once.

## 2.6.5 (2026-12-14)
- Settings → Offline: just "x of y saved"; the long note about recordings that can't be saved is gone.
- More short copies (medal-check recordings).

## 2.6.4 (2026-12-14)
- xeno-canto no longer lets other sites download its files ahead of time, so its recordings could only start loading when play was pressed and could not be saved offline. When a site refuses twice, this device remembers it for a day: the current and next sound are preloaded by a hidden player instead (the browser then plays them from its own cache), and offline saving skips them and says so. After a day it is tried again.
- Fix: the offline download retried refused recordings on every card.
- Sound start times are counted per day and app version (all, xeno-canto only, iPhone / Android / computer) for report 16.
- 124 more short copies (medal-check recordings).

## 2.6.3 (2026-12-14)
- Faster sounds: a recording with our short copy is now chosen over one of about the same rating that has to stream from xeno-canto (around George 87% of study recordings, was 52%).
- Faster silver/gold checks: our copies are played first. More copies (about 4 per bird for checks) are being added over the coming days.
- Found: the shared recording scores timed out on the server, so ratings, flags and load times from others were not reaching anyone. Fixed by SQL snippet 22 (cached every 15 minutes).

## 2.6.2 (2026-12-13)
- Everyone gets a small "Example list" (3 easy birds of their region) to show that own lists are possible. Deleting it is final.
- Places: birds can be taken off a place with × on the Birds tab; "+ Add bird" ticks them back. Removing the place and adding it again brings all its birds back.
- Dropdown: "+ Add location" under the places and "+ Create new empty list" under the lists (no extra popup).
- Fix: deleting the list you were on left it showing at the top; you now move to your last place (or your next list).
- Fix: new users found "Southern Africa" among their places without choosing it.

## 2.6.1 (2026-12-13)
- Adding birds to a list: the "Add the 20 commonest" button is gone.

## 2.6.0 (2026-12-13)
- "+ Add" now offers "Add a new location" or "Create a new empty list".
- Naming a list and removing a place or list use the app's own popup instead of the browser's box ("…github.io says").

## 2.5.9 (2026-12-13)
- Fix: right after an update the app could stay stuck on "Loading…" until refreshed by hand; it now refreshes itself.
- The bar at the top shows just the name and a big arrow. It opens a simple dropdown: a round button per place or list, × to remove one (asks first, progress kept), and "+ Add" for a place or a new list.
- Birds tab: search sits behind a magnifying glass; on a list, "+ Add bird" at the top right and a × on each bird to take it off the list.
- "Add to list" on the bird page opens in the middle of the screen.

## 2.5.8 (2026-12-13)
- Your own bird lists: tap ▾ next to the name at the top (every tab) to make, rename or delete lists and switch between them. Learn only the birds in a list.
- Several places: regions you've used stay in the same ▾ menu, one tap away; "+ Add a place" adds more.
- Birds tab on a list: "+ Add birds" searches every bird; − removes a bird (its progress is kept). The bird page has "+ Add to list".
- On a short list the 4 choices are filled with similar birds from the list's area, so it stays a real test.
- A big "Learning" bar at the top of Study, Birds and Progress shows what you are learning and opens the menu. The region choice moved there from Settings.

## 2.5.7 (2026-12-11)
- Fix: on short windows and small phones the answer buttons' panel stuck out past the sides of the card.

## 2.5.6 (2026-12-11)
- "What's new": a cross at the top right closes it, like Skip.

## 2.5.5 (2026-12-11)
- "What's new": swipe left or right between screens; the popup sits in the middle of the screen.
- The card's sound waits until a start-up popup is closed instead of playing behind it.

## 2.5.4 (2026-12-11)
- "What's new" shows one feature per screen, with Next and Skip. This time: faster sounds, rating bad recordings, better offline download, Install button, feedback.

## 2.5.3 (2026-12-11)
- Settings → Offline: "Stop downloading" button while saving. What's already saved stays.
- Full-size recordings saved before the app had short copies are removed; the short copy plays instead. A background save started before then restarts with the short copies.

## 2.5.2 (2026-12-11)
- Fix: one bird's short copy (XC860402) was empty and played no sound.

## 2.5.1 (2026-12-11)
- Short copies for every bird that allows it: about 1,400 recordings of 779 birds now play from the app itself (faster, and less data).
- Right after the first questions, the first ~20 birds' sounds and photos are saved ahead (about 5 MB; not with Data Saver on).
- Offline: remembered with your account. A new or cleared phone asks once whether to save your birds again; it never downloads them by itself.
- Settings → Offline: "Also download on mobile data" (off by default). Off = carrying on and adding new birds waits for Wi-Fi.
- Saved offline files are kept when the phone runs low on space (where the browser allows it).

## 2.5.0 (2026-12-10)
- "You mix these two up" cards: a flag next to each bird, to rate or flag that bird's recording.

## 2.4.9 (2026-12-10)
- After a short copy ends, pressing play again carries on with the rest of the original recording, as before.

## 2.4.8 (2026-12-10)
- Faster sounds: many recordings now play from the app's own short copies (12 s, about a tenth of the size), served with the app instead of from xeno-canto. Credits say "shortened". More birds get copies as they're made.

## 2.4.7 (2026-12-10)
- After a wrong answer, "Bad recording? It won't count" is now a big button: rate the recording (and say why if it's 1–2 stars) and the miss is taken back.

## 2.4.6 (2026-12-10)
- "Bad recording?" now asks for stars first; 1–2 stars then asks what's wrong (or Skip).
- Bad recordings are cleared out faster: what counts is how the people who rated a recording rated it, so early ratings matter (Supabase snippet 21).

## 2.4.5 (2026-12-10)
- Missed a bird because the recording was bad? Tap "Other sounds louder" or "Bad recording" under the answer: the miss doesn't count and that recording won't play for you again.
- The recording flag now says "Bad recording?".
- Skipping a recording with "Other recording" now counts as a small vote against it for everyone (Supabase snippet 20).
- Offline download: saves only the part of each sound that plays, the birds you're learning first, and photos you've already seen without downloading them again. On Android it keeps going after you close the app; elsewhere it carries on by itself next time. New birds are then saved as they're added.

## 2.4.4 (2026-12-04)
- Feedback box keeps its size (no drag handle; it grows as you type), and the email address is shown in full.

## 2.4.3 (2026-12-04)
- Send feedback from Settings: write a message (with an optional email for a reply) and it goes straight to us, or email it instead. Supabase snippet 19.
- Owner only: a Feedback inbox in Settings, and a badge on the profile circle with the number of new messages.

## 2.4.2 (2026-12-04)
- Small screens: the Install icon now has "Install" written underneath.

## 2.4.1 (2026-12-04)
- Install button left of the profile circle (and in Settings): one tap on Android and computers; on iPhone it shows the Add to Home Screen steps. Hidden once the app is installed.

## 2.4.0 (2026-12-03)
- Opening "More about this bird" shows the photo at full size and scrolls down so the Next bird / Knew it buttons are in view.

## 2.3.9 (2026-12-02)
- App icon redrawn: the three arcs are now true circles around the dot with even gaps, so their rounded ends line up (most visible on the installed app's start screen). Same design and colours.

## 2.3.8 (2026-12-02)
- Phone back button: closes tooltips, popups, sheets and "More about this bird" first, steps back through the first-open questions, and returns to Study from other tabs; it only leaves the app from the Study card with nothing open.
- Faster learning: right answers in a row count extra (2nd in a row +1, 3rd +2, up to +3), and bronze needs 5 points instead of 6, so 2 right in a row from memory earns bronze. Silver and gold checks get the same in-a-row bonus.

## 2.3.7 (2026-12-02)
- Small, zoomed or big-text phones (compact layout): the choice card fits on one screen with no scrolling. Player in one row (play button beside the bar), smaller header and clue, choices in one column, one line each.
- Answer and intro cards: the photo shrinks just enough for name, photo, clue and buttons to fit; after answering from the choices only your pick and the right bird stay listed.
- Phones in general: choices in one column, one line each (no more names broken over 3-4 lines).
- Dev: scripts/sim_phone.py screenshots the cards at any phone size (Playwright with the installed Chrome).

## 2.3.6 (2026-12-02)
- Each new card starts at the top of the page (after the answer had scrolled down).
- Phones with big text settings: tighter choice cards (smaller player, no recording count, more compact choices and clue), so the choices fit without scrolling.

## 2.3.5 (2026-12-02)
- On showing the answer the page scrolls so the Next bird / Knew it buttons are in view, keeping the bird's name on screen.

## 2.3.4 (2026-12-02)
- Compact answered choices keep their green (right) and red (wrong) borders.

## 2.3.3 (2026-12-02)
- After answering from the choices: the choices stay compact (2 columns, smaller player) and the page scrolls to the bird's name and photo if they're out of view.

## 2.3.2 (2026-12-02)
- Answer and intro cards: the bird's name is above the photo, and the photo shrinks on short or zoomed windows so name, photo and buttons fit without scrolling.

## 2.3.1 (2026-12-02)
- Rate / flag is a green flag icon (no emoji) beside the recording on every card, before and after answering.

## 2.3.0 (2026-12-02)
- "Mastered" is now "Learnt", with the medals up front: the popup says "Bronze!" (or Silver / Gold medal), status chips and Progress say Learnt.

## 2.2.9 (2026-12-02)
- Link previews (WhatsApp etc.) show the app icon, title and description (Open Graph tags).

## 2.2.8 (2026-12-02)
- "More about this bird" starts closed on every new bird.
- Header medal counts: each medal's tooltip lists only the birds holding that medal.
- First-open questions: one per page (region, level, names) with Back / Next always visible at the bottom; Next works once you've picked.

## 2.2.7 (2026-11-28)
Clearer screens for new users (own review plus a fresh-eyes review):
- Choice cards: tap a bird to answer, or "I don't know, show me" (counts as a miss, shows the right bird). No more "Show the bird" and self-grading on those cards.
- One instruction per card; medal checks show just the medal next to "Who's calling?".
- Recording line reads "Recording 1 of 50" with an "Other recording ›" button; details are in its tooltip. ⚑ to rate or flag sits beside it after answering.
- Buttons: Got it (intro), Show 4 choices / Remove 2, Skip for now, Done listening (compare), Skip (after a miss). "Did you know it?" above Knew it / Didn't know.
- Answer card: name, photo and sound tip up front; scientific name, family, how common, habitats and your progress in "More about this bird" (remembered open or closed).
- Habitat on the question card reads "Usually in: …".
- Sign-in: the email button says "Email me a code". First-open questions: region first, then level and names (order and habitats stay in Settings). Clearer Good vs Experienced.
- Progress explains mastering as 3 right in a row, details behind "More detail"; "right (last 20)". One word for birds you're learning: "in play".
- Bird page and rating sheet wording; all star levels explained. Settings: "Button colour"; the copy/paste progress code is hidden when signed in.
- Fixed a tooltip showing "&rsquo;".

## 2.2.6 (2026-11-28)
- Behind the scenes: each day's answers record right/wrong, medal checks, newly mastered birds and the app version, so the owner's report can compare versions.

## 2.2.5 (2026-11-28)
- At most 30 birds are being learnt at once, however many are in play, so each comes round often enough to master. The rest wait their turn.
- Experienced level starts with 40 birds (was all of them). "Add all birds now" removed from Progress.

## 2.2.4 (2026-11-28)
- Faster to bronze: 3 right in a row (the last one from memory) masters a bird. 2 right picks in a row now end the choices.
- Confused pairs come up much less often (every 75 cards instead of 25) once one of the two birds is mastered, and stop when both are.

## 2.2.3 (2026-11-28)
- Version number sits inside the tab bar, so it no longer lies over the card on phones with big text.
- On short screens (browser tab, big text) the card's buttons scroll with the card instead of covering the bird's photo.

## 2.2.2 (2026-11-26)
- After signing out (or deleting the account), reloading the app shows the sign-in screen again instead of the study page. Choosing "Continue without an account" is still remembered.

## 2.2.1 (2026-11-26)
- Sign-in screen works like Slack: Continue with Google, or enter your email and Continue to get a sign-in code. "Use a password instead" opens the password sign-in / create account form.
- The version number now shows at the bottom of the welcome / sign-in and first-open question screens too.

## 2.2.0 (2026-11-26)
- No What's new popup for the sign-in code.

## 2.1.9 (2026-11-26)
- Sign in with a code: enter your email, get a one-time code, type it in. No password needed; creates the account if there isn't one. Also offered after "Forgot password?".

## 2.1.8 (2026-11-26)
- First-open name question shows just the name set names, no Merlin hints.

## 2.1.7 (2026-11-26)
- New name sets: Afrikaans, isiZulu (others in English), German, Dutch and French, all from eBird.
- English names show the other common name in brackets where it really differs: Dark-capped (Common) Bulbul on South African names, Common (Dark-capped) Bulbul on US, UK or IOC names. Spelling-only differences (Grey/Gray, hyphens) are left out.

## 2.1.6 (2026-11-26)
- "Easiest to tell apart first" now weighs how common a bird is together with how distinctive its sound is, instead of finishing every distinctive and average bird first. Common look-alikes (warblers, cisticolas, prinias, sunbirds, Cape Weaver) no longer wait behind rare birds. Hadeda still comes before Cape Weaver.
- Birds with only a few atlas records in an area (vagrants, e.g. Dark-capped Bulbul around George) are no longer added to it.

## 2.1.5 (2026-11-26)
- How common a bird is now comes mainly from the bird atlas (SABAP2: birders' full lists, which include birds only heard), not only from iNaturalist photos. Birds heard more than seen, like warblers, cisticolas, prinias, crombecs and swifts, come in sooner; photogenic specials come in later. Levels (Common to Scarce) follow the new order. Near me uses the same correction. Credit in About.

## 2.1.4 (2026-11-26)
- New card layout: one big main button (Show the bird / Knew it / Next bird) with smaller choices under it: Clue and Later as links, and Didn't know as a softer button below Knew it.

## 2.1.3 (2026-11-26)
- New button and level names: Clue, Another clue, Show the bird, Knew it / Didn't know, Later, Next bird, Test me later, No idea, next bird. Levels are now Common / Regular / Uncommon / Scarce (were Beginner / Easy / Medium / Hard).
- The phone's top bar now matches the background colour you picked (was dark green).

## 2.1.2 (2026-11-26)
- Small bird pictures (Birds list, compare cards, "mixed it up with") load a 240 px photo instead of the 500 px one: about a quarter of the data, same look at that size. Answer photos and bird pages stay 500 px. Offline download saves both sizes. Up to 600 seen photos are kept. Offline photos are saved in a way that takes far less of the phone's storage allowance.

## 2.1.1 (2026-11-26)
- Bird photos you've seen are kept on the device (the newest 400), so they show at once next time, also in later sessions and offline. The likely next birds' photos load ahead too. "Delete downloads" also clears them.

## 2.1.0 (2026-11-26)
- Photo and sound credits now look the same: who · linked number (XC… for xeno-canto, iNat … for iNaturalist) · licence. Photo credits show the photographer's name instead of iNaturalist's long text, which sometimes came in another language.

## 2.0.9 (2026-11-26)
- Bird photos: every photo now has an open licence. 162 photos that were "all rights reserved" (or no longer listed) were replaced by openly licensed ones from iNaturalist; Wing-snapping Cisticola has none, so it shows without a photo. Each photo records its licence and when it was checked (scripts/check_photos.py), and a monthly GitHub Action re-checks them.
- Public-domain recordings show "CC0 1.0" instead of just "CC".

## 2.0.8 (2026-11-26)
- Photo credits link to the photo on iNaturalist, like the sound credits link to xeno-canto.

## 2.0.7 (2026-11-26)
- Recordings over 30 seconds are picked less often, as the main recordings and for silver checks: in the owner's 117 flags, long clips were flagged far more often (mostly "other sounds in the way"). 144 birds get a different main recording; ones you rated or flagged keep your choice.

## 2.0.6 (2026-11-26)
- The data choices say "Add my answers (anonymously) to the shared totals", in the popup and in Settings.

## 2.0.5 (2026-11-26)
- Flags and star ratings now count in the shared recording scores for everyone signed in (they're given on purpose), anonymously, also when "add my answers" is unticked. Everything else still only counts people who share. Signed-in users are asked once more (privacy version 5). Supabase snippet 18.

## 2.0.4 (2026-11-26)
- Signed-in users are asked about their data once more, with "help improve the app" ticked: the earlier sheet started with it unticked, so most people left it off without choosing to. They can untick it before saving.

## 2.0.3 (2026-11-26)
- Old mix-ups fade: each right answer on a bird takes 1 off each of its mix-up counts, so a pair you've learnt to tell apart gets fewer compare cards and stops crowding the choices.
- Missing a bird right after getting it right twice in a row costs 1 point instead of 2, so one slip doesn't send a bird you now mostly get right far back.

## 2.0.2 (2026-11-26)
- Long recordings: only the part that plays (the first 15 s or so, plus a few seconds) is downloaded ahead and kept, on every phone including iPhones, instead of the whole file or a hidden player. Much less data, and it's ready sooner. Tapping play again for the rest streams it from where it stopped. Settings → Download still saves whole files for offline use.

## 2.0.1 (2026-11-26)
- Recordings that had to stream are downloaded whole in the background afterwards (up to 3 MB), so next time they play at once, offline too. One recording had made you wait 3 times.

## 2.0.0 (2026-11-25)
- ‹ and › arrows sit either side of "Recording 1 of 48", always on the same line, so they clearly switch recordings of this bird (the longer details had pushed "Previous / Next recording" onto a line of their own, where it looked like "next bird").

## 1.9.9 (2026-11-25)
- Fixes 1.9.8, which didn't load (a typo in a help text).

## 1.9.8 (2026-11-25)
- Learning a bird moves on sooner: a wrong pick from the 4 choices costs 1 point instead of 2, and 3 right answers in a row make a bird nearly mastered (no more choices; one right answer from memory masters it). A bird answered right 20 times and wrong 8 times was still not mastered.

## 1.9.7 (2026-11-25)
- Long recordings play only their first part: at least 15 seconds, longer for recordings people tend to listen to longer. Less has to load, so it starts sooner. Tap play again when it stops to hear the rest.
- Records how long people listen to each recording before answering (Supabase snippet 15), which sets that part per recording.
- A saved recording that won't play is removed from the device, so it downloads fresh next time.

## 1.9.6 (2026-11-25)
- Cards where you pick from birds look clearly different: a smaller player so the choices fit on the screen, "👇 Tap the bird you hear", green-edged choices in two columns, and no green Reveal button (it's a grey "Show answer"), so it can't be mistaken for the listen-and-reveal card (user feedback).
- The player and spacing scale with the screen height, so short screens and larger text settings fit better.
- A recording that won't load is skipped: the next one is tried by itself.

## 1.9.5 (2026-11-25)
- Less waiting for sounds: small recordings (up to 1 MB) are still downloaded ahead whole; bigger ones are no longer downloaded whole: a hidden player loads their start and plays at once when the card comes (Android; iPhones stream as before). Big files stream straight away instead of after 3 seconds.
- Downloading ahead pauses while the current sound is still loading, so it doesn't slow it down.
- Streamed recordings stay loaded for the session (the last 6), so going back to one plays at once. Downloaded ones stay on the device as before.
- Load times are now counted separately for phones and computers (report 12, from this version on).

## 1.9.4 (2026-11-25)
- Habitat focus: birds of your chosen habitats now all come before the others. Spreading out families could pass over the last few focus birds (e.g. forest raptors) in favour of birds from other habitats.

## 1.9.3 (2026-11-25)
- The rating next to a recording's details updates within minutes (everyone's ratings are fetched every 15 minutes, was 6 hours), and shows your own rating ("★ 4 (yours)") until everyone's totals include it.

## 1.9.2 (2026-11-25)
- Rate / flag fetches everyone's ratings again when they are over 10 minutes old, and a few seconds after you rate, so "Everyone" includes recent ratings (yours too).

## 1.9.1 (2026-11-25)
- Tooltips no longer block buttons underneath them (Rate / flag didn't respond on a computer when a tooltip covered it); only a tooltip long enough to scroll catches the mouse, and clicking it closes it.

## 1.9.0 (2026-11-25)
- Rate / flag opens even when the phone still has an older copy of the page.

## 1.8.9 (2026-11-25)
- Everyone's average rating of a recording (★ 3.8 (5)) also shows with the recording's details on the study card (the bird page already showed it).

## 1.8.8 (2026-11-25)
- Rate / flag: before you rate a recording, the stars show everyone's average rating (lighter), with how many ratings it rests on in brackets.

## 1.8.7 (2026-11-25)
- A recording that is still downloading after 3 seconds (and not nearly done) starts playing straight from xeno-canto while it loads, instead of waiting for the whole file.

## 1.8.6 (2026-11-25)
- Load times only count until the sound is ready and starts by itself; if the phone blocked the sound or it was paused, the time until you tapped play is no longer counted as waiting.

## 1.8.5 (2026-11-25)
- "Next recording": the play button shows it is loading straight away, and the next recording is downloaded earlier (right after the current one) and in the right order, so it usually plays at once.

## 1.8.4 (2026-11-25)
- Dropping a recording for everyone also weighs how many people the share rests on: one person flagging it (1 of 1) only moves it to the back; 2 of 2, 2 of 3 or 5 of 10 drop it.

## 1.8.3 (2026-11-25)
- Every rule based on other people's data now counts a share of the people who encountered it, not a fixed number of people: recordings flagged or rated 1-2 by half of the people who heard them are dropped (less than half: moved down by that share); star averages weigh by the share who rated; right-answer rates count from the first answer; often-mixed-up pairs are judged against the people who know both birds.

## 1.8.2 (2026-11-25)
- Slow recordings are judged by the share of the people who played them who had to wait (1 of 1 counts fully, 2 of 10 a little), not by a fixed number of people (Supabase snippet 14).

## 1.8.1 (2026-11-25)
- Big recordings (over 3 MB, known from anyone's download, or over 2 minutes long before that) move behind smaller ones when the bird has another recording.

## 1.8.0 (2026-11-25)
- Load-time totals also get the file size of recordings that were already saved on the device.

## 1.7.9 (2026-11-25)
- Recordings that several people had to wait for move down the play order when the bird has a quicker one; silver and gold cards play quick, short recordings first (Supabase snippet 13).
- On a slow connection (this device waited on more than 15% of recent cards) the app downloads two at a time and more of the likely next birds.

## 1.7.8 (2026-11-25)
- Hint choices: all 4 are from the same habitats, mixed-up birds included (they come first when they share a habitat). Compare cards for two birds you mix up can still pair birds from different habitats.

## 1.7.7 (2026-11-25)
- Hint choices: only birds other people often mix it up with may come from another habitat; your own mix-ups and sound-alikes must share a habitat, like the other choices.

## 1.7.6 (2026-11-25)
- The sound stops when you turn the screen off, switch to another app or close the app.

## 1.7.5 (2026-11-25)
- Hint choices always include up to 2 birds it is often mixed up with: your own mix-ups first, then the ones other people often mix up, then known sound-alikes, even from another habitat.

## 1.7.4 (2026-11-25)
- "Your data" box wording: location is anonymous (rounded to about 10 km, never saved with your account); shared totals have no name and no email.

## 1.7.3 (2026-11-25)
- Records, per recording, whether its sound started straight away or you had to wait (and how long), plus its file size, for the shared totals (Supabase reports 11 and 12). Only counted for people who share.
- The "shared totals" choice is ticked by default (you can untick it before saving; an earlier choice is kept). Everyone signed in is asked once more, since load times are new.

## 1.7.2 (2026-11-25)
- What's new list trimmed to real new features (no rule tweaks).

## 1.7.1 (2026-11-25)
- "What's new" no longer shows a catch-up list of older features the first time: it starts from the current version for everyone.

## 1.7.0 (2026-11-25)
- "What's new" popup once after an update, with only the changes you'll notice and enjoy. Existing users see the recent highlights once.

## 1.6.9 (2026-11-25)
- Hint choices only offer birds that share a habitat with the bird you hear (mixed-up birds and its own family first); others fill in only when too few share one.

## 1.6.8 (2026-11-25)
- The bird's usual habitats show on new-bird cards, on the answer, and on the guess card as a gentle clue (not on "which of the two?" tests).

## 1.6.7 (2026-11-25)
- The 4 choices now show by themselves until a bird is nearly mastered (4 of 6 points, was 2), and always on the card after you missed it. The last step to mastered is named from memory.

## 1.6.6 (2026-11-25)
- Settings → Colours has two rows: Background (Original cream, the default for new users; Stone, Sand, Mist, White, Black) and Green for buttons, links and highlights (Original, Bushveld, Spring, Jade, Moss, Sage).

## 1.6.5 (2026-11-25)
- "Your data" choices instead of one "I agree": saving progress with your account (always on, needed for an account) and adding your answers anonymously to the shared totals (optional, off until you turn it on). Change it any time in Settings → Account. Everyone signed in is asked once.
- Shared totals and the owner's reports only count accounts that chose to share (Supabase snippet 10).
- "Near me" asks before using your location.
- The "Thanks" message after agreeing is gone.

## 1.6.4 (2026-11-24)
- Buttons, links and highlights are always the original green. Settings → Colours now picks only the background: Cream (the original, default), Stone, Sand, Mist, White or Black. Earlier colour picks move to the nearest background.

## 1.6.3 (2026-11-24)
- Icon links get a new address (?v=orig) so browsers drop their cached copy of the temporary icons and show the original green logo.

## 1.6.2 (2026-11-24)
- While a bird is new or shaky (under 2 points), its cards show the 4 choices straight away ("Pick one"). A right pick earns 1 point like a hint; after 2 right picks you name it from memory, and a miss brings the choices back. Not on silver/gold cards. Settings → Playback can turn it off.

## 1.6.1 (2026-11-24)
- The first green theme is back as "Original", with three variations on it: Bushveld (deeper), Spring (brighter) and Jade (bluer). All on the original cream background.

## 1.6.0 (2026-11-24)
- Privacy agreement: signed-in users who haven't agreed to the current privacy policy are asked once ("I agree", or sign out and keep progress on the device). Signing in from the form counts as agreeing. The agreement is saved with the account, so other devices don't ask again; when the policy changes in a way that affects accounts, everyone is asked again.
- Moss is the default colour theme for anyone who hasn't picked one.

## 1.5.9 (2026-11-24)
- Black colour theme: greys with a black accent; in dark mode true black with a white accent.

## 1.5.8 (2026-11-24)
- The original green logo is back (browser tab and home-screen icon).

## 1.5.7 (2026-11-24)
- Calmer colours: solid, muted themes instead of bright gradients. Five greens (Forest, the new default; Fynbos, Eucalyptus, Moss, Olive) plus Savanna, Terracotta, Ocean, Granite and Dusk. Kalahari, Baobab, Sunbird, Protea and Sky are gone (anyone on them gets Forest). Forest-green icon.

## 1.5.6 (2026-11-24)
- Sunset is the default colour theme for everyone who hasn't picked one (the choice in Settings → Colours is still remembered). Sunset-coloured icon.

## 1.5.5 (2026-11-24)
- Silver and gold need 4 points instead of 6 (clean right +2, with a hint +1, one shared total; a miss at silver/gold costs 1 instead of 2).
- Bird page shows points so far: "3 of 6 so far" while learning, "3 of 4 points" towards the next medal. Tips explain the one-total points.
- Celebration confetti in the new colours (no green).

## 1.5.4 (2026-11-24)
- Five more colour themes: Kalahari (golden sand), Baobab (bark brown-grey), Sunbird (crimson), Sky (bright blue) and Granite (charcoal).

## 1.5.3 (2026-11-24)
- Colour themes in Settings → Colours: Savanna (browns, the new default), Sunset, Protea, Ocean and Dusk (the purple one). Saved with your settings; brown icon.

## 1.5.2 (2026-11-24)
- New look: dusk theme (indigo and sunrise colours, rounded Nunito font, new icon).
- "Skip for later" is now on new-bird cards too. A skipped new bird stays away for 40 cards (it could come straight back when it was the only new bird waiting: the next new bird now joins instead); a skipped met bird waits 20 cards.
- Sounds download ahead: this card's sound first, then the sounds of the cards most likely to come next (including the random recordings of silver/gold checks), then this card's next recording.
- The play button shows a ring filling up while its recording downloads, and plays once it's ready.
- Top line shows medal counts (🥉 🥈 🥇) instead of "n mastered".
- Long tooltips fit the screen and scroll.
- After flagging or low-rating a recording, the replacement plays straight away (with autoplay on).
- Privacy: sign-in form links the privacy policy; the policy now covers shared totals, Near me and POPIA rights. Near me sends a location rounded to about 10 km.

## 1.5.1 (2026-11-22)
- Habitats to focus on (Forest, Woodland & bushveld, Fynbos/karoo & scrub, Grassland, Dry/desert & rocky, Wetlands & rivers, Coast & sea, Gardens & towns): birds of the habitats you pick come first, the rest follow. In the first-start survey and in Settings; the bird page shows each bird's habitats. Data from AVONET (CC BY 4.0) plus hand-added habitats for well-known birds.
- The survey also asks which bird names to use.
- "Experienced" level: varied recordings from the start, so a bird you master earns silver straight away.

## 1.5.0 (2026-11-22)
- Medals per bird: 🥉 bronze = mastered on its 1-2 study recordings; 🥈 silver = its varied sounds (random recordings from its other good ones); 🥇 gold = any recording of it, in random order. A mastered bird's check cards are played at the next medal's level, 3 right (6 with hints) earns it.
- Medals are never taken away, and a mastered bird no longer drops back to learning: a miss only brings it back sooner.
- Medals show on the reveal, the Birds list, the bird page (with how far to the next one) and Progress (counts per medal). Popups for silver and gold.
- Birds mastered before this get bronze; their next check comes within 60 cards.
- Silver/gold answers are counted apart, so harder recordings don't make birds look hard in the shared difficulty data or get recordings dropped.

## 1.4.9 (2026-11-18)
- Streak shows "now/record", e.g. 🔥 3/12, at the top and on the Progress tab (at the top it stays visible after a miss, as 0/12).

## 1.4.8 (2026-11-18)
- Compare cards: the second bird's recording downloads while the first plays, and taps on a play button that is still loading are ignored (they used to resume the previous sound, so it took a few taps).

## 1.4.7 (2026-11-18)
- "‹ Previous" next to "Next recording ›", so you can go back through the recordings too (both wrap around).
- Tap or drag the progress bar to jump to any part of a recording.

## 1.4.6 (2026-11-18)
- Each answer is saved against the recording that was playing. Across everyone, recordings people often get right move up (and can become study recordings); one most people get wrong (under 30% after 8 answers) is dropped like a flagged one. A bird's page shows "Everyone: right N% of M answers". Your own rating always wins. Needs the updated supabase/3-shared-recording-scores.sql.

## 1.4.5 (2026-11-18)
- "You mix these two up" compare cards stop once both birds are mastered (they return if you miss either one again).

## 1.4.4 (2026-11-18)
- Pressing "Other recording" before answering is counted per bird and feeds the shared difficulty: pressing it 3+ times on a bird, and at least once per 2 answers, counts as struggling with it. Needs the updated supabase/9-shared-bird-difficulty.sql.

## 1.4.3 (2026-11-18)
- "Other recording" now goes through every xeno-canto recording of the bird made in Africa (39,000 in all), nearest to your region and best quality first, after your study recordings. Each bird's list is only downloaded when you use the button. The recording line shows how far away it was recorded.
- Rate any of them 4-5 stars to make it one of your study recordings.

## 1.4.2 (2026-11-17)
- Re-line-up: birds in play now follow the current order. Met birds far down the order (e.g. weavers and white-eyes lined up before the iconic-first order) are set aside as "Later" with their progress kept, and come back when the order reaches them; mastered and nearly mastered birds stay.
- Shared difficulty scales with the number of users: a bird is hard when at least half of those who answered it 3+ times miss it more than they get it right; a pair counts when a quarter of users mixed it up twice (with one user, that user is the whole base).

## 1.4.1 (2026-11-17)
- Shared difficulty: a bird that 3+ people (and at least half of those who answered it 3+ times) miss more often than they get right moves one group later for new learners; pairs 3+ people mix up are kept apart and used as hint choices. Your iconic birds never move. Needs supabase/9-shared-bird-difficulty.sql.
- Removed the keyboard shortcuts (typing elsewhere while the app had focus answered cards).

## 1.4.0 (2026-11-17)
- Birds waiting in your study set that you haven't met yet are re-picked in the current order (and on every region or order change), so the iconic-first order applies straight away instead of after old picks like Southern Masked Weaver. Birds you've met keep their progress.

## 1.3.9 (2026-11-17)
- Clearer flag reasons, each with a short explanation: Not its typical sound, Sounds like other birds, Other sounds in the way, Bad recording, Wrong bird.
- A bird's page shows why a recording was flagged, and its flag link opens the same choices.

## 1.3.8 (2026-11-17)
- More new birds, less getting stuck: a new bird joins at least every 15 cards (every 30 while 3+ birds are a struggle, instead of none at all); "struggling" now means doing badly now (score 0 or below), not missed as often as got right over all time; a bird missed twice in a row rests about 8 cards instead of coming straight back. In a simulation of 300 cards: 25 birds met instead of 19, and the 3 most-shown birds take 33% of cards instead of 43%.

## 1.3.7 (2026-11-17)
- Cuckoos join the iconic sounds that come first: Red-chested, Black, Diederik, Klaas's, African Emerald, Jacobin, Levaillant's and African Cuckoo. New sound notes for Jacobin, Levaillant's and African Cuckoo.

## 1.3.6 (2026-11-17)
- Iconic sounds come first of all: Southern Boubou, Burchell's Coucal, Jackal Buzzard, Black-headed Oriole, Narina Trogon, both flufftails, Knysna Turaco, Little Rush Warbler, Hadeda, Tambourine Dove, Bar-throated Apalis, Fork-tailed Drongo, Cape Batis and Southern Fiscal (when among the region's 250 commonest).
- Sound notes for Little Rush Warbler and Tambourine Dove.

## 1.3.5 (2026-11-17)
- "Easiest to tell apart first" now really puts distinctive sounds first: all distinctive birds among the region's 150 commonest come before average ones, and similar-sounding families come last (before, common look-alikes like Cape Weaver still beat Hadeda).

## 1.3.4 (2026-11-16)
- Region switch: compare cards, hint choices, "Birds you mix up" and "Birds you miss most" now only use birds of the current region (counts and cards already did). Progress on birds outside the region is kept for when you switch back.

## 1.3.3 (2026-11-16)
- Compare cards ("You mix these two up") are now just a reminder. The "Which of the two?" test comes 3-5 cards later and plays a random one of the pair, not always the first one heard.
- "Skip for later": a met bird comes back about 8 cards later; on a new-bird card it moves that bird to the back of the queue.
- Version number sits just above the tab bar.

## 1.3.2 (2026-11-16)
- Progress keeps a small per-day log (answers, birds mastered) and how many cards each bird took to master, for the owner's anonymous usage reports (supabase/reports.sql).

## 1.3.1 (2026-11-16)
- Flag reason reworded: "Can't hear the bird / too many sounds / noise".

## 1.3.0 (2026-11-16)
- New flag reason: "Too many other sounds (birds, noise)".

## 1.2.9 (2026-11-16)
- Shared flags and ratings: a recording 2+ signed-in people flagged (or rated 1-2) is dropped for everyone; average ratings order the rest. Your own rating, flag or "Use anyway" always wins. Needs rec_scores() from supabase/setup.sql.
- Volume is now a small speaker icon next to the progress bar; the slider slides out on hover or tap, and follows a loudness curve so the whole range is audible.
- Hints show a "Sound clue" (the bird's memory aid, with words from the options' names hidden) above the choices.

## 1.2.8 (2026-11-16)
- Volume slider under the play bar, remembered per device. Hidden on iPhone/iPad, where only the phone's volume buttons work.

## 1.2.7 (2026-11-16)
- "Remember it" sound notes for the 71 practice-list birds that had none (136 birds in all), so intro cards show one. Learning order unchanged.

## 1.2.6 (2026-11-16)
- "Can sound like" replaced by "You often mix it up with", built only from your own mix-ups (2+ times). The bird page says "You've mixed it up with".

## 1.2.5 (2026-11-16)
- New learning order "Easiest to tell apart first" (default; also in the survey and Settings): common birds with distinctive calls come first, and birds that sound alike are spread out.
- "Remember it" memory aids and "Can sound like" notes after you answer and on each bird's page.
- Progress: "Birds you mix up" and "Birds you miss most", with play buttons to compare.
- Hints use sound-alike birds as choices.
- Big Bird Day countdown removed.

## 1.2.4 (2026-11-16)
- Version numbers start at 1.0.0 for the first public version.

## 1.2.3 (2026-11-13)
- Signing out or deleting your account goes back to the welcome screen.

## 1.2.2 (2026-11-13)
- Version number shown small and faint at the bottom of the screen.

## 1.2.1 (2026-11-13)
- Settings: region picked from the same tree-and-search list as the survey (Android's dropdown wrapped long names).

## 1.2.0 (2026-11-13)
- Region search results tidier on phones.

## 1.1.9 (2026-11-12)
- Full app: 853 Southern African birds, 52 regions, Near me.
- iNaturalist recordings where xeno-canto has none.

## 1.1.8 (2026-11-12)
- Fixed the wrong bird's sound or photo after quick answers.
- No new birds while three or more met birds are still a struggle.

## 1.1.7 (2026-11-12)
- Full-size bird photos again; answer buttons stay pinned in reach.

## 1.1.6 (2026-11-12)
- Hints offer 4 birds instead of naming the family.

## 1.1.5 (2026-11-12)
- Streak counts birds right in a row, with a record.

## 1.1.4 (2026-11-12)
- Sync no longer swaps the current card; faster, smoother audio.

## 1.1.3 (2026-11-12)
- Profile circle in the page corner on desktop.

## 1.1.2 (2026-11-12)
- Bird photos scaled to fit instead of cropped.

## 1.1.1 (2026-11-12)
- Answer buttons stay in view on small screens.

## 1.1.0 (2026-11-12)
- Profile circle; delete my account.

## 1.0.9 (2026-11-12)
- Forgot password.

## 1.0.8 (2026-11-12)
- Google sign-in.

## 1.0.7 (2026-11-12)
- Privacy policy page.

## 1.0.6 (2026-11-12)
- Choose a region or sub-region.

## 1.0.5 (2026-11-12)
- Separate sign-in and create-account tabs; replay the welcome screen and survey.

## 1.0.4 (2026-11-12)
- First-open survey: experience level and region.

## 1.0.3 (2026-11-12)
- Welcome screen with sign-in on first open.

## 1.0.2 (2026-11-12)
- Email and password sign-in.

## 1.0.1 (2026-11-12)
- Sign in and sync progress across devices.

## 1.0.0 (2026-11-12)
- First public version: learn George / Wilderness birds by sound.
