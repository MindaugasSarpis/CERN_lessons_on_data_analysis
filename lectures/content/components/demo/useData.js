/*
 * useData.js — a demo's data, by the name of its file.
 *
 *   const data = useData('p10_yearly_means')     // a ref: null, then the file's content
 *   const data = useData(() => props.src)        // follows the prop
 *
 * The files are lectures/content/data2027/<name>.json, written by the week's
 * data script (figures/src/data2027/pNN_*.py). They are imported lazily, one
 * chunk a file with its content hash in the name, so a deck downloads only
 * the files its demos ask for and a browser never shows old numbers after a
 * deploy. `src` may carry a folder or ".json" (as the first briefs wrote it):
 * "data/p10_yearly_means.json" names the same file.
 *
 * A component holds no data constants: every number it draws comes from here.
 */
import { shallowRef, toValue, watchEffect } from 'vue'

const files = import.meta.glob('../../data2027/*.json')
const loading = new Map()
const loaded = new Map()

export function dataName(src) {
  return String(src ?? '').replace(/^.*\//, '').replace(/\.json$/, '')
}

export function loadData(src) {
  const name = dataName(src)
  if (!loading.has(name)) {
    const load = files[`../../data2027/${name}.json`]
    loading.set(name, load
      ? load().then((m) => { loaded.set(name, m.default); return m.default })
      : Promise.reject(new Error(`useData: no file data2027/${name}.json`)))
  }
  return loading.get(name)
}

export function useData(src) {
  const data = shallowRef(null)
  watchEffect(() => {
    const name = dataName(toValue(src))
    if (!name) { data.value = null; return }
    if (loaded.has(name)) { data.value = loaded.get(name); return }
    loadData(name).then((d) => {
      if (dataName(toValue(src)) === name) data.value = d
    }).catch((e) => console.error(`[demo] ${e.message}`))
  })
  return data
}
