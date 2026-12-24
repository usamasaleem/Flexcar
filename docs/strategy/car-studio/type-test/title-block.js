// State belongs to the current Shadow preview. A refresh resets the fixture.
function mountTitleBlock(footer, {initial, current}) {
  footer.classList.add('title-block')
  footer.innerHTML = `<button type="button" class="apply">
    <span class="change"></span>
    <span class="commit">APPLY<svg viewBox="0 0 16 16" aria-hidden="true">
      <path d="M1 8h13m-5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6"/>
    </svg></span>
  </button><span class="announcement" role="status"></span>`
  const button = footer.querySelector('button')
  const change = button.querySelector('.change')
  const announcement = footer.querySelector('.announcement')
  let committed = initial
  let timer

  function render(state) {
    button.dataset.state = state
    button.disabled = state !== 'pending'
    if (state === 'applied') change.textContent = 'SOFTNESS ' + committed + ' · SET'
    else if (state === 'idle') change.textContent = 'NO CHANGE'
    else change.textContent = committed == null ? 'SOFTNESS ' + current :
      'Δ SOFTNESS ' + committed + ' → ' + current
    button.setAttribute('aria-label', state === 'pending'
      ? 'Apply shadow softness ' + (committed == null ? '' : 'from ' + committed + '% ') + 'to ' + current + '%'
      : change.textContent)
  }
  function update(next) {
    clearTimeout(timer)
    current = next
    announcement.textContent = ''
    render(current === committed ? 'idle' : 'pending')
  }
  button.onclick = () => {
    if (button.disabled) return
    committed = current
    render('applied')
    announcement.textContent = 'Shadow softness set to ' + committed + '%'
    timer = setTimeout(() => render('idle'), 1200)
  }
  update(current)
  return {update, reset() { committed = initial; update(initial) }}
}
