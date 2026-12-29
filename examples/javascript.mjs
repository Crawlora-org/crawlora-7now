import { SevenNowClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SevenNowClient({ apiKey });

  const stores = await client.stores({ address: "350 5th Ave, New York, NY" });
  console.log("stores", stores);
  const search = await client.search({ store_id: "39226", q: "pizza" });
  console.log("search", search);
