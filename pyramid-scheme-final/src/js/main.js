const $ = id => document.getElementById(id);
const page = location.pathname.split('/').pop().replace('.html', '') || 'index';
let token = localStorage.getItem('token');
let me = null;
const go = name => location.href = '/pages/' + name + '.html';

async function api(path, options = {}) {
  if (token) options.headers = { ...options.headers, Authorization: 'Bearer ' + token };
  const res = await fetch('/api' + path, options);
  const data = await res.json();
  if (!res.ok) throw new Error(typeof data.detail === 'string' ? data.detail : 'Please check what you typed');
  return data;
}
const sendJson = (path, body) => api(path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });

function logout() {
  localStorage.removeItem('token');
  token = me = null;
}

function addPost(box, post, mine) {
  const card = document.createElement('article');
  card.className = 'card';
  const author = document.createElement('div');
  author.className = 'post-author';
  author.textContent = '@' + post.username + ' · ' + new Date(post.created).toLocaleString();
  const text = document.createElement('p');
  text.className = 'post-body';
  text.textContent = post.text;
  const button = document.createElement('button');
  button.className = 'like-btn' + (!mine && post.liked ? ' liked' : '');
  button.textContent = mine ? 'Delete post' : '♡ ' + post.likes + ' · Like';
  button.onclick = async () => {
    await api('/posts/' + post.id + (mine ? '' : '/like'), { method: mine ? 'DELETE' : 'POST' });
    showPosts();
  };
  card.append(author, text, button);
  box.append(card);
}

async function showPosts() {
  const posts = await api('/posts');
  if (page === 'feed') {
    $('feedCount').textContent = posts.length + ' posts';
    $('statPosts').textContent = posts.length;
    $('statUsers').textContent = (await api('/users/count')).users;
    $('feed').replaceChildren();
    posts.forEach(post => addPost($('feed'), post, false));
  } else {
    const mine = posts.filter(post => post.username === me.username);
    $('postCount').textContent = mine.length;
    $('myPosts').replaceChildren();
    mine.forEach(post => addPost($('myPosts'), post, true));
  }
}

async function start() {
  if (token) {
    try { me = await api('/users/me'); } catch { logout(); }
  }
  if (!me && (page === 'feed' || page === 'profile')) return go('login');
  if (me) {
    $('authLink').textContent = '@' + me.username;
    $('authLink').href = '/pages/profile.html';
    for (const id of ['topAvatar', 'composeAvatar', 'profileAvatar']) {
      if ($(id)) $(id).textContent = me.username[0].toUpperCase();
    }
  }

  if (page === 'signup') $('signupForm').onsubmit = async event => {
    event.preventDefault();
    try {
      await sendJson('/auth/signup', { username: $('signUser').value.trim(), password: $('signPass').value, bio: $('signBio').value });
      go('login');
    } catch (error) { $('signMsg').textContent = error.message; }
  };

  if (page === 'login') $('loginForm').onsubmit = async event => {
    event.preventDefault();
    try {
      const data = await api('/auth/login', { method: 'POST', body: new URLSearchParams({ username: $('loginUser').value, password: $('loginPass').value }) });
      localStorage.setItem('token', data.access_token);
      go('feed');
    } catch (error) { $('loginMsg').textContent = error.message; }
  };

  if (page === 'feed') {
    $('postText').oninput = () => $('charCount').textContent = $('postText').value.length;
    $('postForm').onsubmit = async event => {
      event.preventDefault();
      try {
        await sendJson('/posts', { text: $('postText').value });
        $('postForm').reset();
        $('charCount').textContent = 0;
        showPosts();
      } catch (error) { alert(error.message); }
    };
    showPosts();
  }

  if (page === 'profile') {
    $('profileName').textContent = '@' + me.username;
    $('profileBio').textContent = me.bio || 'No bio yet.';
    $('logoutBtn').onclick = () => { logout(); location.href = '/'; };
    $('clearBtn').onclick = async () => {
      if (!confirm('Delete all your posts?')) return;
      for (const post of await api('/posts')) {
        if (post.username === me.username) await api('/posts/' + post.id, { method: 'DELETE' });
      }
      showPosts();
    };
    showPosts();
  }
}
start();
