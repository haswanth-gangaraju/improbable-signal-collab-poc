async function loadChannels() {
  const res = await fetch('/api/channels');
  const data = await res.json();
  const list = document.getElementById('channel-list');
  list.innerHTML = '';

  data.channels.forEach((channel) => {
    const li = document.createElement('li');
    li.className = 'channel';

    const healthClass = channel.health >= 90 ? 'good' : 'warn';
    const itemsHtml = channel.items.map((item) => `<li>${item}</li>`).join('');

    li.innerHTML = `
      <h2>${channel.name}</h2>
      <div class="health ${healthClass}">Health: ${channel.health}%</div>
      <small>Last updated: ${new Date(channel.last_updated).toLocaleString()}</small>
      <ul class="item-list">${itemsHtml}</ul>
    `;

    list.appendChild(li);
  });
}

loadChannels().catch((err) => {
  console.error(err);
});
