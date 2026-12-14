# FOXROAR Studio and Website Concept

FOXROAR is a collaborative Florida creative studio developed by Eric Fox and his collaborator. It brings together hand-selected minerals, hand-poured orgonite, sacred geometry, visual art, and original ambient sound. **Crystalline Ascension by FOXROAR** is the name used on the site for the collection and its material practice. FOXROAR is the identity that connects the objects, drawings, and music.

> Where matter meets meaning.

The work starts with close observation. Crystal faces, the way resin sets, the proportions of a drawing, and the way sound changes the feeling of a room all offer different ways to pay attention. For Fox, patterns found through that process can mirror something he recognizes in spiritual life. The website presents that connection through things visitors can actually see and hear, alongside Fox’s account of what they mean to him.

## Creative direction

- **Science and spirit.** Draw on natural structure, organic chemistry, and advanced technology as sources of visual and conceptual inspiration. Discuss observable materials and processes in concrete terms. Describe spiritual resonance as personal experience and avoid promises of healing, protection, or measurable effects.
- **Voice.** Precise, tactile, curious, quietly strange, and warm. Confidence comes from showing the work, naming materials, explaining the choices, and giving the audience room to reflect.
- **Identity.** The current site uses the ornate gold script FOXROAR wordmark with the fox at the left and the lion at the right. Earlier work includes Eric’s uppercase silver-and-gold animal wordmark and a blue-and-gold Studios Lab crest. The current script mark anchors the header and footer.
- **Art direction.** Obsidian and charcoal give the work a gallery setting. Antique gold, silver, warm ivory, and occasional violet echo the materials. Use elegant serif display type, subtle geometry, dark frames, and generous spacing. The homepage adds a violet glow around the framed drawing and a soft glint on hover, with motion respecting the visitor’s reduced-motion preference.
- **Photography and artwork.** Lead with original FOXROAR work. Show an overall view, detail, and a sense of scale where useful. Process images can show drawing, pouring, finishing, and the finished piece. Use real artwork and specimen photography for listings.

## Collections and studio work

Sacred geometry comes first in the studio’s visual story, followed by natural crystal, bowls, and pyramids. The website opens with an original jewel-toned drawing and uses the studio gallery to connect pattern, material, and handmade form.

| Practice | Role |
| --- | --- |
| Sacred geometry and visual art | Original hand-drawn studies and paintings, with room for the process and inspiration behind each piece. |
| Crystals and minerals | Hand-selected specimens presented through their structure, texture, inclusions, and character. |
| Orgonite bowls | The signature form. One-of-one hand-poured vessels, with distinct profiles and compositions. |
| Pyramids | Layered resin, mineral, and metal pieces built around a geometric axis. |
| Coasters | A small-format functional series in development. |
| Custom pieces | A proposed commission path for form, color, materials, or symbols chosen with the customer. |

The bowls and pyramids each have a dedicated panel that keeps photographs and descriptions together. The bowl panel includes two views of different vessels. For future collection pages, give each object its own record with materials, dimensions, scale, care, availability, and the story of how it was made.

## Website experience

The site is a gallery and home base for FOXROAR. Its opening introduces the studio’s point of view, then leads visitors through the work and gives them a way to explore the collection, watch the process, or listen.

| Section | Current experience |
| --- | --- |
| Homepage and studio | Fox-and-lion branding, “Where matter meets meaning,” an original drawing, and a studio introduction grounded in observation and handwork. |
| Collection | Six featured works with eBay links and a path to the wider Crystalline Ascension inventory. |
| Orgonite practice | Dedicated bowls and pyramids panels, a preview of coasters, and a custom-work section. |
| Sacred Geometry in Motion | A drawing-film series introduction and a preview of the first study, “Drawing the Pattern.” |
| FOXROAR Audio | “Enter the sound field” marks the transition into audio. The section features a visitor-initiated 30-second preview of “Mapping Light Realms,” its embedded music video, and a link to Foxroar Chill Music. |
| Studio list | A placeholder form for The First Signal. It displays a message and clears the field. Email capture and delivery still need to be connected. |
| Related projects | Floating orbs link to WORLDS and Sacred Guidance, with app names shown on hover or focus and a reduced-motion presentation. |

## Film and sound

**Sacred Geometry in Motion** pairs the making of a drawing with Fox’s explanation of its structure and inspiration. Each episode can follow three beats. Draw the piece in real time or a quiet time-lapse, reflect on what inspired it, and let original FOXROAR sound carry the finished image. **FOXROAR Studio** is the proposed YouTube channel for the drawing films. The website can embed finished episodes as they become available.

**Foxroar Chill Music** houses the music already linked on the site. “Mapping Light Realms” brings original sound, sacred geometry, and moving image together. Future sound pairings can connect particular works and collections through mood, such as spacious acoustic music with clear quartz or organic rhythmic ambience with ocean-inspired pieces. Playback starts by visitor choice.

## Sales and launch plan

- **Website.** Use the site to tell the studio’s story, present selected work, and give visitors a clear path to collection drops, commissions, films, and music.
- **eBay.** Keep the Crystalline Ascension marketplace as a path for discovery and existing sales. The current site sends buyers to featured listings and the wider inventory.
- **Instagram.** Use FOXROAR for visual discovery, process clips, music excerpts, and launch announcements. Link posts or profile highlights back to the relevant section of the site when possible.
- **The First Signal.** The proposed opening collection brings together a small selection of specimens, handmade forms, and original art. Studio-list subscribers can eventually receive release notices, drawing films, studio notes, and commission openings.
- **Direct sales and commissions.** A future storefront could support limited drops, one-of-one inventory, and a commission inquiry form with examples, starting prices, and expected turnaround. Shopify was discussed as one option. Platform choice, inventory synchronization, fulfillment, and policy details remain open.

## Source and local preview

The current site is a static HTML, CSS, and JavaScript project. The deployable site lives in `dist/` and uses local assets for the wordmark, studio photography, artwork, and listing images. External services supply fonts, the embedded music video, and marketplace links.

| Path | Purpose |
| --- | --- |
| `dist/index.html` | Page structure, content, section anchors, and external destinations |
| `dist/styles.css` and `dist/gallery.css` | Site-wide styling, responsive layout, and current gallery treatment |
| `dist/listings.js` | eBay listing IDs and titles used by the collection |
| `dist/script.js` | Featured listing rendering, audio preview, floating portals, and signup placeholder |
| `dist/assets/` | Artwork, imagery, marks, and other local media |

From the repository root, run `python3 -m http.server 8000 --directory dist` and open `http://localhost:8000/`. No JavaScript build step is required.

## Decisions ahead

1. Film and publish the first drawing study, then connect the series and channel to the site.
2. Connect the studio list to an email service before inviting signups.
3. Select the first drop and confirm product photography, availability, pricing, and fulfillment.
4. Define commission scope, lead times, and the inquiry process.
5. Decide whether to add direct checkout and how FOXROAR’s eventual custom domain should be configured.
6. Confirm repository visibility and sharing rights for the source, photos, artwork, logos, and music before making any of them public.
