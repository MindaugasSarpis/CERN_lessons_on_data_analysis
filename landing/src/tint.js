// The scene's blue follows the course's look: `--accent-tint` on :root (written by `course landing build`) is the look's
// accent as a share of the base accent, per channel; 1 1 1 in the base look.
const css = typeof document === 'undefined' ? '' : getComputedStyle(document.documentElement).getPropertyValue('--accent-tint');
const share = css.trim().split(/\s+/).map(Number);
/** GLSL: multiply a blue of a shader by it. */
export const TINT = `vec3(${(share.length === 3 && share.every((v) => v >= 0) ? share : [1, 1, 1]).map((v) => v.toFixed(4)).join(', ')})`;
