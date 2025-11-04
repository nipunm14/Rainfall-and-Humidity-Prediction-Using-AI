// Existing chart setup

let rainfallChart = new Chart(document.getElementById('rainfallChart'), {
  type: 'line',
  data: {
    labels: ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7"],
    datasets: [{
      label: "Rainfall (mm)",
      data: [2, 4, 3, 6, 5, 7, 9], // initial dummy data
      borderColor: "#2db4f5",
      borderWidth: 2,
      fill: false,
      tension: 0.4
    }]
  },
  options: {
    plugins: { legend: { display: false } },
    scales: { x: { display: false }, y: { display: false } }
  }
});


let humidityChart = new Chart(document.getElementById('humidityChart'), {
  type: 'line',
  data: {
    labels: ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7"],
    datasets: [{
      label: "Humidity (%)",
      data: [70, 72, 75, 74, 78, 80, 82], // initial dummy data
      borderColor: "#29d19d",
      borderWidth: 2,
      fill: false,
      tension: 0.4
    }]
  },
  options: {
    plugins: { legend: { display: false } },
    scales: { x: { display: false }, y: { display: false } }
  }
});


// 🔹 Function to call backend
document.getElementById("predictBtn").addEventListener("click", getPrediction);

async function getPrediction() {
  let temp_max = document.getElementById("temp").value;
  let Humidity_Avg = document.getElementById("humidity").value;


  let response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      temp_max: temp_max,
      Humidity_Avg: Humidity_Avg
    })
  });

  let result = await response.json();

  // Update result cards
  document.getElementById("outputRainfall").innerHTML = result.rainfall_prediction[0].toFixed(2) + " <span>mm</span>";
  document.getElementById("outputHumidity").innerHTML = result.humidity_prediction[0].toFixed(2) + " <span>%</span>";
  
  rainfallChart.data.datasets[0].data = result.rainfall_prediction;
  humidityChart.data.datasets[0].data = result.humidity_prediction;
  rainfallChart.update();
  humidityChart.update();
}

function getWeatherDescription(code) {
  if (code === 0) return "Clear sky";
  if (code >= 1 && code <= 3) return "Partly cloudy";
  if (code >= 45 && code <= 48) return "Foggy";
  if (code >= 51 && code <= 57) return "Drizzle";
  if (code >= 61 && code <= 65) return "Rain";
  if (code >= 66 && code <= 67) return "Freezing rain";
  if (code >= 71 && code <= 75) return "Snow";
  if (code >= 80 && code <= 82) return "Rain showers";
  if (code >= 85 && code <= 86) return "Snow showers";
  if (code === 95) return "Thunderstorm";
  if (code >= 96 && code <= 99) return "Thunderstorm with hail";
  return "Unknown";
  }


async function getTodayWeather() {
  const url = "https://api.open-meteo.com/v1/forecast?latitude=26.9124&longitude=75.7873&current_weather=true";

  try {
    const response = await fetch(url);
    const data = await response.json();

    console.log("API response:", data); // Debugging

    if (data.current_weather) {
      const current = data.current_weather;
      document.getElementById("todayTemp").innerText = `${current.temperature} °C`;
      document.getElementById("todayWind").innerText = `${current.windspeed} km/h`;
      const description = getWeatherDescription(current.weathercode);
      document.getElementById("todayWeatherCode").innerHTML = description;
    } else {
      document.getElementById("todayTemp").innerText = "No data";
    }
  } catch (error) {
    console.error("Fetch failed:", error);
    document.getElementById("todayTemp").innerText = "Error fetching data";
  }
}

window.onload = () => {
  getTodayWeather();
};