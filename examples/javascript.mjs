import { KlookClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new KlookClient({ apiKey });

  const categories = await client.categories({  });
  console.log("categories", categories);
  const search = await client.search({ query: "museum", city_id: 28 });
  console.log("search", search);
