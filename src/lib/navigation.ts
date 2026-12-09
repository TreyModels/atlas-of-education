import type {Values} from '../types'
import {familyRoutes} from './familyRoutes'
export const sections=new Set(['main-content','result-title','controls-title','model-explanation','method','education-models','school-systems','planning-lab','angkor-case','fertility-models','shadow-models','deep-history','political-economy','extension-field-schools'])
export function parseLocation(hash:string){const [page,section]=hash.replace(/^#/,'').split('/');return {route:page==='home'?'':page,section:section??''}}
export function sectionHash(route:string,section:string){if(!sections.has(section))throw Error('Unknown section');return '#'+(route||'home')+'/'+section}
export function preserveHandoff(defaults:Values,previous:Values|undefined,values:Values){return {...defaults,...previous,seed:values.seed,upstream:{...values}}}

const bySlug = new Map<string, string>(familyRoutes.map(r => [r.slug, r.family]))
const byFamily = new Map<string, string>(familyRoutes.map(r => [r.family, r.slug]))

/** Path of the site root, e.g. "/atlas-of-education/", whether we are on the root or on a family page. */
export function rootPath(pathname = window.location.pathname) {
  const parts = pathname.split('/')
  const last = parts[parts.length - 1] === '' ? parts.length - 2 : parts.length - 1
  if (last >= 0 && bySlug.has(parts[last])) return parts.slice(0, last).join('/') + '/'
  return pathname.endsWith('/') ? pathname : pathname.slice(0, pathname.lastIndexOf('/') + 1)
}

/** Family named by the path, if the page is a family URL. */
export function familyFromPath(pathname = window.location.pathname) {
  const seg = pathname.slice(rootPath(pathname).length).replace(/\/(index\.html)?$/, '')
  return bySlug.get(seg)
}

export const slugForFamily = (family: string) => byFamily.get(family)

/** Route and section for the current address: the hash wins; otherwise a family URL such as /guangzhou/. */
export function currentLocation(){const h=parseLocation(window.location.hash);if(h.route||h.section)return h;const family=familyFromPath();return family?{route:'story-'+family,section:''}:h}
/** Address for an in-app id ("story-shadow", "story-shadow/shadow-models", "catalogue", ""). Families get their own path. */
export function urlFor(id:string){const {route,section}=parseLocation('#'+id);const slug=route.startsWith('story-')?slugForFamily(route.slice(6)):undefined;const root=rootPath()+window.location.search;if(slug)return rootPath()+slug+'/'+window.location.search+(section?'#'+route+'/'+section:'');return root+(id&&id!=='home'?'#'+id:'')}
