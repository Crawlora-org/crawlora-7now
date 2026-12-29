use crawlora_7now::{Client, ModelSevennowStoresResponseDoc, SevenNowStoresParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .seven_now
        .stores(SevenNowStoresParams {
            address: Some("350 5th Ave, New York, NY".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelSevennowStoresResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
