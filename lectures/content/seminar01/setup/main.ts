// Lecture 1 (2027) alone. Nothing of the 3D world is defined here: the stage, its forms, the visuals and the
// clip player are the toolkit's packages (slidev-addon-stage, slidev-addon-visuals, slidev-addon-videos).
//
// The toolkit's clip player under a second name: the course's own components/VideoPlayer.vue shadows the
// addon's <VideoPlayer> in every deck, and the stage's tools find a slide's clip through the addon's player.
// The seminar slides write <StageVideoPlayer src="…">; scripts/videos.py still reads the clip's name there.
import VideoPlayer from 'slidev-addon-videos/components/VideoPlayer.vue'
// Every file of public/figures/s01/ by name, so the build's figure pruning keeps them in this deck.
import '../assets.js'

export default ({ app }) => {
  app.component('StageVideoPlayer', VideoPlayer)
}
