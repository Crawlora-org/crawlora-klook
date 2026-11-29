use crawlora_klook::{Client, KlookCategoriesParams, ModelKlookCategoriesResponse};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .klook
        .categories(Default::default())
        .await?;
    let data: ModelKlookCategoriesResponse = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
