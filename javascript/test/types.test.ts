import { SevenNowClient } from "../src/index.js";

const client = new SevenNowClient({ apiKey: "test-key" });
void client.catalog({"store_id": "sample"});
void client.request("7now-catalog", {"store_id": "sample"});
const streamResponse: Promise<Response> = client.request("7now-catalog", {"store_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("7now-catalog", {"store_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.catalog({"store_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("7now-catalog", {"store_id": "sample", "lat": 1, "lon": 1, "skip": 1, "limit": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("7now-catalog", {"store_id": "sample"}, { responseType: "text" });
void rawText;


void client.popular();
void client.request("7now-popular");
// @ts-expect-error The selected operation requires its documented params.
void client.catalog();
