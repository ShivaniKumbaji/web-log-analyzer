const BASE_URL = "http://127.0.0.1:5000";
let chartInstance = null;

async function uploadLog() {
  const fileInput = document.getElementById("fileInput");
  const statusDiv = document.getElementById("status");

  if (!fileInput.files.length) {
    alert("Please choose a file");
    return;
  }

  const file = fileInput.files[0];
  console.log(`Uploading file: ${file.name} (${file.size} bytes)`);

  const formData = new FormData();
  formData.append("file", file);

  statusDiv.innerHTML = "⏳ Uploading file...";
  document.getElementById("results").style.display = "none";

  try {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 300000);  // 5 minute timeout

    console.log(`Starting upload to ${BASE_URL}/analyze`);
    const response = await fetch(`${BASE_URL}/analyze`, {
      method: "POST",
      body: formData,
      signal: controller.signal
    });
    
    clearTimeout(timeoutId);
    console.log(`Response received: status ${response.status}`);

    if (!response.ok) {
      let errorData;
      try {
        errorData = await response.json();
      } catch (e) {
        errorData = { error: response.statusText };
      }
      throw new Error(errorData.error || `Server error: ${response.status}`);
    }

    const data = await response.json();
    console.log("Backend response received:", data);
    
    if (data.error) {
      throw new Error(data.error);
    }
    
    statusDiv.innerHTML = "⏳ Processing results...";
    showResults(data);
  } catch (error) {
    console.error("Upload failed:", error);
    if (error.name === 'AbortError') {
      statusDiv.innerHTML = `❌ Error: Request timeout. File may be too large or network too slow.`;
    } else {
      statusDiv.innerHTML = `❌ Error: ${error.message}`;
    }
  }
}

function showResults(data) {
  const statusDiv = document.getElementById("status");

  // Verify we have data
  console.log("showResults called with data:", data);
  
  if (!data.total_requests && data.total_requests !== 0) {
    statusDiv.innerHTML = "⚠️ No data received from server";
    return;
  }

  statusDiv.innerHTML = "✅ Analysis complete";

  const processingTime = data.processing_time_sec || 0;

  // Display results with fallback values
  document.getElementById("time").innerText = processingTime + " sec";
  document.getElementById("total").innerText = data.total_requests || "0";
  document.getElementById("codes").innerText =
    JSON.stringify(data.status_codes || {}, null, 2);
  document.getElementById("errors").innerText = (data.errors && data.errors.length) || "0";

  // Make results visible
  const resultsDiv = document.getElementById("results");
  if (resultsDiv) {
    resultsDiv.style.display = "block";
    console.log("Results div made visible");
  }

  // Draw chart if we have status codes
  if (data.status_codes && Object.keys(data.status_codes).length > 0) {
    setTimeout(() => drawChart(data.status_codes), 100);
  } else {
    console.warn("No status codes to display");
  }
}

function drawChart(statusCodes) {
  try {
    console.log("Drawing chart with data:", statusCodes);
    
    const chartContainer = document.getElementById("chartContainer");
    const canvas = document.getElementById("chart");
    
    if (!canvas) {
      console.error("Canvas element not found");
      return;
    }
    
    if (!chartContainer) {
      console.error("Chart container not found");
      return;
    }

    // Show chart container
    chartContainer.style.display = "block";
    console.log("Chart container displayed");

    const labels = Object.keys(statusCodes).sort();
    const values = labels.map(code => statusCodes[code]);

    console.log("Labels:", labels);
    console.log("Values:", values);

    // Destroy existing chart if it exists
    if (chartInstance) {
      chartInstance.destroy();
      console.log("Previous chart destroyed");
    }

    try {
      const ctx = canvas.getContext("2d");
      
      chartInstance = new Chart(ctx, {
        type: "bar",
        data: {
          labels: labels.map(code => `HTTP ${code}`),
          datasets: [{
            label: "Number of Requests",
            data: values,
            backgroundColor: [
              "#10b981",  // Green for 2xx
              "#f59e0b",  // Amber for 3xx
              "#ef4444",  // Red for 4xx
              "#dc2626"   // Dark red for 5xx
            ],
            borderColor: [
              "#059669",
              "#d97706",
              "#dc2626",
              "#991b1b"
            ],
            borderWidth: 2
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          indexAxis: 'x',
          plugins: {
            legend: {
              display: true,
              position: 'top',
              labels: {
                padding: 20,
                font: {
                  size: 14
                }
              }
            },
            title: {
              display: true,
              text: 'HTTP Status Code Distribution',
              font: {
                size: 16
              }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              title: {
                display: true,
                text: 'Count'
              },
              ticks: {
                callback: function(value) {
                  return value.toLocaleString();
                }
              }
            },
            x: {
              title: {
                display: true,
                text: 'HTTP Status Code'
              }
            }
          }
        }
      });
      
      console.log("Chart created successfully");
    } catch (chartError) {
      console.error("Error creating chart:", chartError);
    }
  } catch (error) {
    console.error("Error in drawChart:", error);
  }
}
