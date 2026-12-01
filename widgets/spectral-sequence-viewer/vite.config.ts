import { defineConfig } from "vite";
import { fileURLToPath } from "node:url";

export default defineConfig(({ mode }) => ({
  resolve: {
    alias: mode === "test-source"
      ? [{
          find: /^(\.\.\/\.\.\/|\/)dist\/spectral-sequence-viewer\.js$/,
          replacement: fileURLToPath(new URL("./src/index.ts", import.meta.url)),
        }]
      : [],
  },
  build: {
    lib: {
      entry: "src/index.ts",
      formats: ["es"],
      fileName: () => "spectral-sequence-viewer.js",
    },
  },
}));
