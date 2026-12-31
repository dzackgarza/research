import { defineConfig } from "@playwright/test";

const sourceTests = process.env.SPECTRAL_SEQUENCE_SOURCE_TEST === "1";
const mode = sourceTests ? " --mode test-source" : "";

export default defineConfig({
  testDir: "tests",
  use: {
    baseURL: "http://127.0.0.1:4180",
    launchOptions: { executablePath: process.env.CHROMIUM_PATH },
  },
  webServer: [
    {
      command: sourceTests
        ? "bun run --no-install vite --mode test-source --host 127.0.0.1 --port 4180 --strictPort"
        : "python3 -m http.server 4180 --bind 127.0.0.1",
      port: 4180,
    },
    {
      command: `bun run --no-install vite${mode} --host 127.0.0.1 --port 4181 --strictPort`,
      port: 4181,
    },
  ],
});
