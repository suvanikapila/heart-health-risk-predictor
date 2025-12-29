let step = 0;
const steps = document.querySelectorAll(".step");
const progressBar = document.getElementById("progressBar");

function v(id) {
  return parseInt(document.getElementById(id).value || 0);
}

function nextStep() {
  steps[step].classList.remove("active");
  step++;
  steps[step].classList.add("active");
  progressBar.style.width = ((step) / steps.length) * 100 + "%";
}

function calculateRisk() {
  steps[step].classList.remove("active");
  document.querySelector(".dashboard").style.display = "block";
  progressBar.style.width = "100%";

  const age = v("age");
  const height = v("height") / 100;
  const weight = v("weight");

  const bmi = (weight / (height * height)).toFixed(1);
  document.getElementById("bmiValue").innerText = `${bmi}`;

 
  const bmiIcon = document.getElementById("bmiIcon");
  const bmiReason = document.getElementById("bmiReason");

  if (bmi < 18.5) {
    bmiIcon.innerText = "⚠️";
    bmiReason.innerText = "Low body weight may reduce physical resilience.";
  } else if (bmi < 25) {
    bmiIcon.innerText = "✅";
    bmiReason.innerText = "Healthy weight supports efficient heart function.";
  } else if (bmi < 30) {
    bmiIcon.innerText = "⚖️";
    bmiReason.innerText = "Extra weight can increase cardiac workload.";
  } else {
    bmiIcon.innerText = "🚨";
    bmiReason.innerText = "High body weight significantly stresses the heart.";
  }

 
  let score =
    age / 2 +
    v("familyHeart") +
    v("familyMeta") +
    v("activity") * 2 +
    v("smoking") * 3 +
    v("alcohol") +
    v("sleep") +
    v("stress") * 2 +
    v("diet") * 2;

  score = Math.min(100, Math.round(score));

  document.getElementById("riskPercent").innerText = `${score}%`;
  document.getElementById("riskCircle").style.strokeDashoffset =
    377 - (377 * score) / 100;

  document.getElementById("riskMessage").innerText =
    score < 30 ? "Low Risk" :
    score < 60 ? "Moderate Risk" :
    "High Risk";

  
  let lifestyleScore = 10 - (
    v("activity") +
    v("smoking") +
    v("alcohol") +
    v("sleep") +
    v("stress") +
    v("diet")
  );

  lifestyleScore = Math.max(0, lifestyleScore);
  document.getElementById("lifeScore").innerText = `${lifestyleScore} / 10`;

  const lifeReasons = document.getElementById("lifeReasons");
  lifeReasons.innerHTML = "";

  if (v("activity") === 2) lifeReasons.innerHTML += "<li>🏃 Low physical activity</li>";
  if (v("sleep") === 2) lifeReasons.innerHTML += "<li>😴 Poor sleep routine</li>";
  if (v("stress") === 2) lifeReasons.innerHTML += "<li>🧘 High stress levels</li>";
  if (v("diet") === 2) lifeReasons.innerHTML += "<li>🥗 Unbalanced diet</li>";
  if (v("smoking") === 2) lifeReasons.innerHTML += "<li>🚬 Smoking habit</li>";

  if (lifeReasons.innerHTML === "") {
    lifeReasons.innerHTML = "<li>🌟 Healthy and balanced lifestyle habits</li>";
  }


  document.getElementById("explainText").innerText =
    "Your heart risk score reflects age, family history, lifestyle habits, and daily well-being patterns.";


  const tips = document.getElementById("tips");
  tips.innerHTML = "";
  if (score > 30) tips.innerHTML += "<li>🚶 Increase daily physical activity</li>";
  if (v("stress") === 2) tips.innerHTML += "<li>🧘 Practice stress-relief techniques</li>";
  if (v("diet") === 2) tips.innerHTML += "<li>🥗 Improve diet consistency</li>";
  if (v("sleep") === 2) tips.innerHTML += "<li>😴 Maintain a regular sleep schedule</li>";
}
