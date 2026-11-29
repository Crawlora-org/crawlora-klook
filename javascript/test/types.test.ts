import { KlookClient } from "../src/index.js";

const client = new KlookClient({ apiKey: "test-key" });
void client.activity({"activity_id": 1});
void client.request("klook-activity", {"activity_id": 1});
const streamResponse: Promise<Response> = client.request("klook-activity", {"activity_id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("klook-activity", {"activity_id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.activity({"activity_id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("klook-activity", {"activity_id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("klook-activity", {"activity_id": 1}, { responseType: "text" });
void rawText;


void client.attractionsCategories();
void client.request("klook-attractions-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.activity();
