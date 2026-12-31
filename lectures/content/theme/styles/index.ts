import '@slidev/client/styles/layouts-base.css'
import './fonts.css'
import './tokens.css'
import './layouts.css'
import './custom-slides.css'
import './mermaid-styles.css'
import './animations.css'
import './code.css'
import './monaco.css'
// The figures' face (Figure Serif) and its sizes for every deck: the interactive
// components and the 3D explainers read --font-figure. @font-face is lazy, so a
// deck that draws no such figure downloads no font file.
import '../../components/figure-look/figure-look.css'
// The 2027 decks: their two faces and their look. Every rule of course-2027.css
// starts with `.course-2027` (set on <html> by global-top.vue), so a 2026 deck
// is drawn as before; the font files load only where a rule names the family.
import './fonts-2027-signs.css'
import './fonts-2027-faces.css'
import './course-2027.css'
// The look proposal (branch r27-s2): every rule starts with `html.look-s2`.
import './look-s2.css'
