const API_BASE_URL = "http://127.0.0.1:8000";

async function generateCampaign() {
  const idea = document.getElementById("idea").value;
  const brandTone = document.getElementById("brandTone").value;
  const targetAudience = document.getElementById("targetAudience").value;

  const status = document.getElementById("status");
  const resultSection = document.getElementById("result");

  if (!idea || !brandTone || !targetAudience) {
    status.textContent = "Please fill all fields.";
    return;
  }

  status.textContent = "Generating campaign...";
  resultSection.classList.add("hidden");

  try {
    const response = await fetch(`${API_BASE_URL}/generate-campaign`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        idea: idea,
        brand_tone: brandTone,
        target_audience: targetAudience
      })
    });

    const data = await response.json();

    if (!response.ok) {
      status.textContent = "Something went wrong while starting the task.";
      console.error(data);
      return;
    }

    const taskId = data.task_id;
    status.textContent = "Task started. Waiting for result...";

    checkResult(taskId);

  } catch (error) {
    status.textContent = "Backend connection failed.";
    console.error(error);
  }
}

async function checkResult(taskId) {
  const status = document.getElementById("status");

  const interval = setInterval(async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/result/${taskId}`);
      const data = await response.json();

      if (data.status === "pending") {
        status.textContent = "Still processing...";
      }

      if (data.status === "success") {
        clearInterval(interval);
        status.textContent = "Campaign generated successfully!";
        displayResult(data.result);
      }

      if (data.status === "failed") {
        clearInterval(interval);
        status.textContent = "Task failed: " + data.error;
      }

    } catch (error) {
      clearInterval(interval);
      status.textContent = "Error checking task result.";
      console.error(error);
    }
  }, 2000);
}

function displayResult(result) {
  const text = result.text_assets;
  const images = result.image_assets;

  document.getElementById("result").classList.remove("hidden");

  document.getElementById("blogPost").textContent = text.blog_post;
  document.getElementById("instagramCaption").textContent = text.instagram_caption;
  document.getElementById("newsletter").textContent = text.newsletter;
  document.getElementById("seoTitle").textContent = text.seo_title;
  document.getElementById("seoDescription").textContent = text.seo_description;
  document.getElementById("seoKeywords").textContent = text.seo_keywords.join(", ");

  const tweetsList = document.getElementById("tweets");
  tweetsList.innerHTML = "";

  text.tweets.forEach(tweet => {
    const li = document.createElement("li");
    li.textContent = tweet;
    tweetsList.appendChild(li);
  });

  const imageContainer = document.getElementById("images");
  imageContainer.innerHTML = "";

  images.forEach(url => {
    const img = document.createElement("img");
    img.src = url;
    img.alt = "AI generated marketing image";
    imageContainer.appendChild(img);
  });
}