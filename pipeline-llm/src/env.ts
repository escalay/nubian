import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT_ENV = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../.env');

/** Returns the variable from the shell or the repo-root .env (shell wins), or exits with a hint. */
export const requireEnv = (name: string): string => {
  if (existsSync(ROOT_ENV)) process.loadEnvFile(ROOT_ENV);
  const value = process.env[name];
  if (!value) {
    console.error(`Error: ${name} is not set. Copy .env.example to .env at the repo root and fill it in, or export it in your shell. See docs/getting-started.md.`);
    process.exit(1);
  }
  return value;
};
