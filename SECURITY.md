# Security Policy

This repository is the public SREW Projects website at https://www.srewprojects.com.

## Supported deployment

The live site is the Astro build on Vercel, plus the serverless handlers in `api/`.

## Reporting a vulnerability

Email the site owner through the contact address published on https://www.srewprojects.com/contact. Do not open a public issue for a suspected secret leak or an unpatched weakness.

## Secrets

API keys, Google Apps Script URLs, and similar credentials belong in the Vercel project environment. They must not be committed. If a credential has appeared in git history, rotate it even after the file is cleaned.
