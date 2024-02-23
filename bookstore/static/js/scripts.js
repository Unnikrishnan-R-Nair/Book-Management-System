
// book detail

let desc = document.querySelector('.book-detail .card-body p.card-text:nth-of-type(2)').innerText

if (desc.length > 49) {
    
    document.querySelector('.book-detail .card-body p.card-text:nth-of-type(2)').innerHTML = desc.slice(0, 250) + '...'
}