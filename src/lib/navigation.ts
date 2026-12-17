import type {Values} from '../types'
export const sections=new Set(['main-content','result-title','controls-title','model-explanation','method','education-models','school-systems','planning-lab','angkor-case','fertility-models','shadow-models','deep-history','political-economy','extension-field-schools'])
export function parseLocation(hash:string){const [page,section]=hash.replace(/^#/,'').split('/');return {route:page==='home'?'':page,section:section??''}}
export function sectionHash(route:string,section:string){if(!sections.has(section))throw Error('Unknown section');return '#'+(route||'home')+'/'+section}
export function preserveHandoff(defaults:Values,previous:Values|undefined,values:Values){return {...defaults,...previous,seed:values.seed,upstream:{...values}}}
/** Route for this page load. A route in the hash wins; an empty or section-only hash falls back to the page's own project (set by <meta name="atlas-route"> on per-project pages). */
export function resolveRoute(hash:string,metaRoute:string|null){const parsed=parseLocation(hash);const page=hash.replace(/^#/,'').split('/')[0];if(!page)return {route:metaRoute??'',section:parsed.section};if(sections.has(page))return {route:metaRoute??'',section:page};return parsed}
/** The page's own route from its per-project <meta name="atlas-route">, or null on the root page. */
export function metaRoute(){return typeof document==='undefined'?null:document.querySelector('meta[name="atlas-route"]')?.getAttribute('content')??null}
/** A hash URL that keeps the current path, so pushState never jumps from a project page back to the root under <base>. */
export function localHash(hash:string){return location.pathname+location.search+hash}
