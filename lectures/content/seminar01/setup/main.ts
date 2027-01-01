// Lecture 1 (2027) alone. Nothing of the 3D world is defined here: the stage, its forms, the visuals and the
// clip player are the toolkit's packages (slidev-addon-stage, slidev-addon-visuals, slidev-addon-videos).
//
// The seminar slides write <StageVideoPlayer src="…">, the toolkit's clip player under its second name (the
// course's own components/VideoPlayer.vue shadows the addon's <VideoPlayer> in every deck); the addon ships
// that name itself since v1.0.0-rc.12. scripts/videos.py reads the clip's name there.
// Every file of public/figures/s01/ by name, so the build's figure pruning keeps them in this deck.
import '../assets.js'

// Where the seminar's music bed is served: beside the films, on the course's release `videos` (the one
// address of components/VideoPlayer.vue, VITE_VIDEO_BASE), and from the local copy public/videos/ in dev and
// in an offline build (VITE_VIDEOS_LOCAL_FIRST=1 with --keep-videos), as the films are. The slides write
// <StageSoundtrack :src="$s01Music" …>.
const VIDEO_BASE = (import.meta.env.VITE_VIDEO_BASE || 'https://github.com/MindaugasSarpis/CERN_lessons_on_data_analysis/releases/download/videos').replace(/\/$/, '')
const LOCAL_FIRST = import.meta.env.DEV || import.meta.env.VITE_VIDEOS_LOCAL_FIRST === '1'
const MUSIC = 's01_wonder_act3.m4a'

export default ({ app }) => {
  app.config.globalProperties.$s01Music = LOCAL_FIRST ? `videos/${MUSIC}` : `${VIDEO_BASE}/${MUSIC}`
}
