// load results via AJAX
fetch('/api/v1/results').then(r=>r.json()).then(data=>{
    const tbody=document.getElementById('results-body');
    data.forEach(r=>{
        const tr=document.createElement('tr');
        tr.innerHTML=`<td>${r.date}</td><td>${r.opponent}</td><td>${r.result}</td><td>${r.gf}</td><td>${r.ga}</td>`;
        tbody.appendChild(tr);
    });
});
