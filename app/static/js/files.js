// file-related JS
function ingest(id){
    fetch('/api/v1/ingest', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({file_id:id})})
    .then(r=>r.json()).then(console.log);
}
