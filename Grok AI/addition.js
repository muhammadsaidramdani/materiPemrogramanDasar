function generateProblems() {
  const worksheet = document.getElementById("worksheet");
  worksheet.innerHTML = ""; // Clear existing problems

  for (let i = 0; i < 10; i++) {
    const num1 = Math.floor(Math.random() * 100);
    const num2 = Math.floor(Math.random() * 100);

    const problemDiv = document.createElement("div");
    problemDiv.className = "problem";

    const p1 = document.createElement("p");
    p1.textContent = num1;
    problemDiv.appendChild(p1);

    const p2 = document.createElement("p");
    p2.textContent = "+" + num2;
    problemDiv.appendChild(p2);

    const hr = document.createElement("hr");
    hr.className = "line";
    problemDiv.appendChild(hr);

    const sumP = document.createElement("p");
    sumP.className = "sum";
    sumP.textContent = " "; // Empty space for answer
    problemDiv.appendChild(sumP);

    worksheet.appendChild(problemDiv);
  }
}

function printWorksheet() {
  window.print();
}
