// One shareable URL per model family: https://treymodels.github.io/atlas-of-education/<slug>/
// Used by the app router and by the build step that writes dist/<slug>/index.html.
export const familyRoutes = [
  { family: 'shadow', slug: 'guangzhou', title: 'Does the sorting machine find talent? Guangzhou', description: 'The Atlas’s featured model: 342 calibrated versions of Guangzhou’s schooling pipeline, with home, teachers, tutoring, boarding and admission routes separated by exact decomposition.' },
  { family: 'education', slug: 'education-and-work', title: 'Education and work', description: 'Models of credentials, schooling and work: what schooling does to jobs, wages and signals.' },
  { family: 'systems', slug: 'school-systems', title: 'School systems', description: 'Cohorts, teachers, classrooms and budgets followed through school systems, with enrolment forecasts for East Asian systems.' },
  { family: 'extension', slug: 'field-schools', title: 'Farmer field schools and food politics', description: 'Can training farmers change what they know without making adoption pay? Mechanism models and historical cards.' },
  { family: 'angkor', slug: 'angkor', title: 'Angkor', description: 'How food, labour, authority and climate interact: a guided reconstruction and experiments on institutions, flight, relocation and uncertainty.' },
  { family: 'deephistory', slug: 'deep-history', title: 'Deep history · Human dispersal', description: 'How did people get from Africa to Australia? A paleo-landscape model of the exit from Africa.' },
  { family: 'fertility', slug: 'fertility', title: 'Fertility and family formation', description: 'Why did fertility fall off its path, and what can still move it? Exploratory models across six economies.' },
  { family: 'politics', slug: 'political-economy', title: 'Political economy', description: 'Can enforcement change corruption when obligations outlast a campaign? Four stored model versions.' },
  { family: 'planning', slug: 'planning', title: 'Planning toolkit', description: 'Education-planning methods in the UN tradition: projections, flows and feasibility checks.' },
] as const

