const likeForm = document.getElementById('like-form');

if (likeForm) {
    likeForm.addEventListener('submit', async function (event) {
        event.preventDefault();

        const likeButton = document.getElementById('like-btn');
        const likeCount = document.getElementById('like-count');

        const response = await fetch(likeForm.action, {
            method: 'POST',
            headers: {
                'X-CSRFToken': likeForm.querySelector(
                    '[name=csrfmiddlewaretoken]'
                ).value,
                'X-Requested-With': 'XMLHttpRequest'
            }
        });

        if (response.ok) {
            const data = await response.json();

            likeButton.textContent = data.liked ? '♥ Unlike' : '♡ Like';
            likeButton.classList.toggle('liked', data.liked);
            
            likeCount.textContent = `${data.like_count} likes`;
        }
    });
}