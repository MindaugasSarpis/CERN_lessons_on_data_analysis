/*
 * look-s2.ts: the colours of the look proposal, read from the toolkit's one
 * tokens file (presentation-style, tokens.json) and set as the theme's own
 * variables on <html>. The same file makes the figures' Matplotlib style and
 * the palette of The Way, so a colour changes in one place.
 *
 * Three values are the look's own and are not in the tokens file yet: the
 * ground of a slide (the stage's deep black, as the Tokyo talk sets it) and
 * the two inks of a large number (the talks' kit: the number, the word that
 * names it). They are set in theme/styles/look-s2.css.
 */
import tokens from 'presentation-style/tokens.json'

export function applyLookTokens() {
  const dark = (tokens as any).dark as Record<string, string>
  const root = document.documentElement.style
  for (const name of ['fg', 'fg-2', 'dim', 'accent', 'warn', 'ok', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6'])
    if (dark[name]) root.setProperty(`--${name}`, dark[name])
  // No amber in the look: what is wrong or missing takes the palette's coral
  // (c2), so every component that reads --warn follows, in every deck.
  if (dark.c2) root.setProperty('--warn', dark.c2)
}
