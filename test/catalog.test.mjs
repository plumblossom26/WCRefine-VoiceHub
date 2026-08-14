import test from "node:test";
import assert from "node:assert/strict";
import { filterCatalog } from "../src/server.mjs";

test("catalog supports category and keyword filtering", () => {
  const result = filterCatalog(new URL("http://localhost/v1/audio/voice/catalog?contentType=anime&q=派蒙&limit=10"));
  assert.ok(result.total >= 1);
  assert.ok(result.items.every((voice) => voice.contentType === "anime"));
  assert.ok(result.items.some((voice) => voice.name.includes("派蒙")));
});
