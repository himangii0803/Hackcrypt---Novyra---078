fetch("/dashboard/mood-data")
    .then(res => res.json())
    .then(data => {
        const dates = data.map(x => x.time);
        const moods = data.map(x => x.mood);

        new Chart(document.getElementById("moodChart"), {
            type: "line",
            data: {
                labels: dates,
                datasets: [{
                    label: "Mood Trend",
                    data: moods.map(m => moodToNumber(m)),
                    borderColor: "#6CA9FF",
                    backgroundColor: "rgba(108,169,255,0.3)",
                    tension: 0.4,
                }]
            },
            options: {
                scales: {
                    y: {
                        ticks: {
                            callback: v => numberToMood(v)
                        }
                    }
                }
            }
        });
    });

function moodToNumber(m) {
    const map = {
        "happy": 5,
        "excited": 4,
        "neutral": 3,
        "stressed": 2,
        "sad": 1,
        "crisis": 0
    };
    return map[m.toLowerCase()] || 3;
}

function numberToMood(n) {
    const map = {
        5: "😊",
        4: "🌟",
        3: "😐",
        2: "😟",
        1: "😢",
        0: "⚠️"
    };
    return map[n] || "😐";
}
