export const SITE_URL = 'https://home-space.app';
export const REPO = 'https://github.com/home-space-app/home-space';

/** Main navigation. `section` marks the link of the page being shown. */
export const MAIN_NAV = [
  { href: '/#deploy', label: 'Deploy' },
  { href: '/#features', label: 'Features' },
  { href: '/#apps', label: 'Apps' },
  { href: '/docs/', label: 'Docs', section: 'docs' },
  { href: '/news/', label: 'News', section: 'news' },
  { href: '/#roadmap', label: 'Roadmap' },
  { href: '/#open-source', label: 'Open source' },
];

export const FOOTER_NAV = [
  { href: '/#deploy', label: 'Deploy' },
  { href: '/#features', label: 'Features' },
  { href: '/#apps', label: 'Apps' },
  { href: '/docs/', label: 'Docs' },
  { href: '/news/', label: 'News' },
  { href: `${REPO}/releases/latest`, label: 'Downloads', external: true },
  { href: REPO, label: 'GitHub', external: true },
  { href: `${REPO}/issues`, label: 'Report an issue', external: true },
];

/** Docs navigation: path under /docs/ and label, by section. */
export const DOCS_NAV = [
  { title: 'Get started', items: [['', 'Install the server'], ['installer/', 'Guided install']] },
  { title: 'Guides', items: [['nginx/', 'Reverse proxy with nginx'], ['host-folders/', 'Data in host folders'], ['keycloak/', 'Sign in with Keycloak'], ['oidc/', 'Other OIDC providers']] },
  { title: 'Reference', items: [['configuration/', 'Environment variables']] },
] as const;
