# STÖRTEBEKER & CO. — Submission note

## The idea

Hamburg, 1400: Klaus Störtebeker is beheaded and, as the legend has it, keeps walking. He walks straight into a cubicle at Hansa Global, a modern maritime conglomerate. He is still a pirate, and still a living Old Master oil painting, brushstrokes and all, in an office where everything and everyone else is photographic. Nobody mentions it.

When the executives post record profits, keep their bonuses and put eleven of his colleagues on a layoff list, Klaus is offered an exit package for himself alone. He has turned down that bargain before. So he does what he knows best: he leads a mutiny.

A deadpan workplace mockumentary collides with a painted swashbuckler. Every memory of 1400 takes over the frame as paint spreads outward from Klaus. Coming back is a hard cut to the fluorescent lights. When the eleven follow him into the shareholder meeting, they turn to paint too.

## Characters

- **Klaus Störtebeker.** Pirate captain then, Senior Associate now. Same coat, same code: everyone gets an equal share.
- **Anna Weber.** The accountant at the next desk, the one who says things straight, and the first name on the list. In 1400, his first mate.
- **Dr. Heinrich Voss.** The chief executive, who never names a bad thing plainly ("rightsizing"). In 1400, the merchant Klaus robs.
- **Sabine.** HR, always smiling, always "pleased to offer". In 1400, the council official who offers Klaus his bargain.
- **Felix.** The new Head of Maritime Strategy. His father is on the board.
- **The eleven.** The colleagues on the list. In 1400, the crew Klaus walked past to set free.

## Where it lives

An episodic comedy for **RTL+**. The legend gives each season its arc, and each episode pairs one office crisis with one 1400 memory. A **vertical cut** (included, 9:16) suits short-form and vertical drama, and the self-contained cold opens could anchor a **linear** comedy slot.

## How it was made with FLUX

All images and video are FLUX: **FLUX 3.1 Image** for stills and **FLUX 3 Video** for clips. Audio, editing and the cut were done outside FLUX. Every prompt and command is in each draft's `prompts.md` (`draft-1/`, `draft-2/`), and `prompts-expanded.md` beside it holds the paste-ready version.

1. **Identity sheets.** For each character, a photographic head-and-shoulders sheet, then costume sheets as edits of it: modern clothes stay photographic, and 1400 costumes are repainted as Old Master oil paintings. The same face carries across both eras.
2. **Klaus, painted.** An edit of his photographic sheet into a painted one (`K-02`). Every shot of Klaus starts from it.
3. **Location plates.** Photographic Hamburg office plates, and painted 1400 plates for the deck, the cabin and the square.
4. **Keyframes.** Composed from the references in fixed prompt blocks, so each character is described identically every time. Where FLUX refused a composition, the frame was built in two steps from an image that had already passed, for example Klaus alone first, then an edit that adds a colleague. The recipe for each frame is recorded in `draft-1/prompts.md`.
5. **Video.** Image-to-video drafts using BFL's multi-shot prompt structure: timed beats, audio per beat, and quoted dialogue given to a named speaker on screen. Two rules keep Klaus painted while everything around him is photographic: a locked-off camera, and painted start *and* end keyframes. The paint transitions are also start/end pairs: a photographic frame, then the same frame repainted.
6. **Finals.** The kept drafts were enhanced from their draft cache with `draft_enhance`, then cut together with the clip audio. Music and titles were added in the edit.
