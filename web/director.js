/* Direttore: for whoever leads the choir. A song's page gives each part's first note on four large
   piano keys, a transposition, the previous and next song in the running order, and the form at a
   glance: every stanza's opening words in the order sung, the refrain (R.) after them. Built for a phone
   held in one hand: the keys and the song buttons sit in the lower half. */
const Director = (() => {
  const solfege = {C:'Do', D:'Re', E:'Mi', F:'Fa', G:'Sol', A:'La', B:'Si'};
  const sharps = ['Do', 'Do♯', 'Re', 'Re♯', 'Mi', 'Fa', 'Fa♯', 'Sol', 'Sol♯', 'La', 'La♯', 'Si'];
  const flats = ['Do', 'Re♭', 'Re', 'Mi♭', 'Mi', 'Fa', 'Sol♭', 'Sol', 'La♭', 'La', 'Si♭', 'Si'];
  const held = 1.7;  // as the starting note before a count-in
  let list = [], current = null, shift = 0;
  const sounding = {};
  const $ = id => document.getElementById(id);
  const partsOf = song => UI.voices.filter(voice => song.parts[voice]);

  /* The note's Italian name: as printed in the original key; transposed, spelled for the new key
     (sharps in sharp keys, flats in flat keys). */
  function noteName(note) {
    if (!shift) {
      const [, letter, accidental = ''] = note.pitch.match(/^([A-G])(#{1,2}|b{1,2})?/);
      return solfege[letter] + accidental.replace(/#/g, '♯').replace(/b/g, '♭');
    }
    let fifths = (current.key_fifths ?? current.performance.bars[0]?.key_fifths ?? 0) + 7 * shift;
    while (fifths > 6) fifths -= 12;
    while (fifths < -6) fifths += 12;
    return (fifths < 0 ? flats : sharps)[((note.midi + shift) % 12 + 12) % 12];
  }

  /* Up to five words from a run of cues ("Ve-", "ni-", "te," → "Venite"), then an ellipsis. */
  function opening(cues) {
    const words = []; let word = '';
    for (const cue of cues) {
      word += cue.text.replace(/-$/, '');
      if (!cue.text.endsWith('-')) { words.push(word); word = ''; }
      if (words.length >= 5) break;
    }
    return words.join(' ').replaceAll('‿', ' ').replace(/^[“‘"']+/, '').replace(/[,.;:!?’”"']+$/, '') + '…';
  }

  /* The form, read from the melody's words (else the part that sings most): one line per stanza or section, in
     the order sung (repeats and verse_order included), the refrain (R.) with its words every time. */
  function plan(song) {
    const lyrics = song.performance.lyrics;
    const parts = partsOf(song);
    const lead = lyrics[parts[0]]?.length ? parts[0] : parts.reduce((best, part) => (lyrics[part]?.length || 0) > (lyrics[best]?.length || 0) ? part : best);
    const runs = [];
    for (const cue of lyrics[lead] || []) {
      const section = cue.section || 'verse', last = runs.at(-1);
      if (!last || last.verse !== cue.verse || last.section !== section) runs.push({verse:cue.verse, section, cues:[]});
      runs.at(-1).cues.push(cue);
    }
    // A pickup sung at the end of the previous section (one or two syllables) opens its stanza.
    for (let i = runs.length - 2; i >= 0; i--) {
      if (runs[i].cues.length <= 2 && runs[i + 1].verse === runs[i].verse && runs[i].section !== runs[i + 1].section) {
        runs[i + 1].cues.unshift(...runs[i].cues); runs.splice(i, 1);
      }
    }
    return runs.map(run => {
      const words = opening(run.cues);
      const mark = run.section === 'verse' ? String(run.verse) : run.section === 'chorus' ? t('chorusShort') : t(run.section);
      return {mark, words, section:run.section};
    });
  }

  function firstNote(part) {
    const note = current.performance.events[part]?.[0];
    if (!note) return null;
    const bar = current.performance.bars.find(b => note.start >= b.start && note.start < b.start + b.duration);
    return {note, enters:bar && bar !== current.performance.bars[0] ? bar.measure : null};
  }

  function renderKeys() {
    const parts = partsOf(current);
    $('director-keys').style.setProperty('--keys', Math.min(4, parts.length));
    $('director-keys').classList.toggle('many', parts.length > 4);
    $('director-keys').replaceChildren(...parts.map(part => {
      const first = firstNote(part), button = document.createElement('button');
      button.type = 'button'; button.className = 'pitch-key'; button.dataset.part = part;
      button.style.setProperty('--key-ink', UI.ink[part]);  // the voice's ink, as on its playlist cover
      const name = UI.voice(part).group;
      button.innerHTML = `<span class="pk-part">${UI.esc(name)}</span>
        <span class="pk-note">${first ? UI.esc(noteName(first.note)) : '—'}</span>
        <span class="pk-enters">${first?.enters ? UI.esc(t('entersAt', {n:first.enters})) : ''}</span>`;
      button.setAttribute('aria-label', first ? t('playPartNote', {part:name, note:noteName(first.note)}) : name);
      button.disabled = !first;
      if (first) press(button, part, first.note);
      return button;
    }));
  }

  /* A tap sounds the part's first note; holding a key half a second plays the part from its first
     note on the piano at the song's tempo, as long as the key is held, for at most ten seconds:
     up to the last bar line within them (cut at ten seconds if even the first bar is longer). */
  const longPress = 500, phraseSeconds = 10;
  function phrase(part) {
    const {events, bars} = current.performance, first = events[part][0], spb = 60 / (current.tempo || 96);
    const limit = first.start + phraseSeconds / spb;
    const lines = bars.map(b => b.start + b.duration).filter(end => end > first.start && end <= limit + 1e-9);
    const end = lines.length ? Math.max(...lines) : limit;
    return events[part].filter(note => note.start >= first.start && note.start < end).map(note => ({...note, start:note.start - first.start, duration:Math.min(note.duration, end - note.start)}));
  }
  function stop(part) {
    sounding[part]?.handles.forEach(handle => handle.stop()); clearTimeout(sounding[part]?.timer);
    const key = $('director-keys').querySelector(`[data-part=${part}]`);
    if (key) delete key.dataset.sounding;
    delete sounding[part];
  }
  function sound(part, notes, kind) {
    unlockAudio();  // the app's audio context (player.js), unlocked from this tap
    Playlist.pause();
    stop(part);
    const spb = 60 / (current.tempo || 96), at = audio.currentTime + .02;
    const handles = notes.map(note => Sounds.play(audio, audio.destination, {midi:note.midi + shift, start:at + note.start * spb, duration:note.duration * spb, kind:'piano', level:.16}));
    const length = Math.max(...notes.map(note => note.start + note.duration)) * spb;
    const key = $('director-keys').querySelector(`[data-part=${part}]`);
    key.dataset.sounding = kind;
    sounding[part] = {kind, handles, timer:setTimeout(() => { delete key.dataset.sounding; delete sounding[part]; }, length * 1000)};
  }
  function press(button, part, note) {
    let timer, long = false;
    button.addEventListener('pointerdown', () => {
      long = false; clearTimeout(timer);
      timer = setTimeout(() => { long = true; sound(part, phrase(part), 'phrase'); }, longPress);
    });
    // Letting go ends the phrase.
    for (const type of ['pointerup', 'pointercancel', 'pointerleave']) button.addEventListener(type, () => { clearTimeout(timer); if (long) stop(part); });
    button.addEventListener('contextmenu', event => event.preventDefault());  // no long-press menu
    button.onclick = () => {
      if (long) { long = false; return; }  // the end of a long press
      sound(part, [{...note, start:0, duration:held}], 'note');
    };
  }

  function renderTranspose() {
    $('director-transpose').textContent = shift ? t(Math.abs(shift) === 1 ? 'semitone' : 'semitones', {n:(shift > 0 ? '+' : '−') + Math.abs(shift)}) : t('originalKey');
    $('director-down').disabled = shift <= -6; $('director-up').disabled = shift >= 6;
  }
  function setShift(next) { shift = Math.max(-6, Math.min(6, next)); renderTranspose(); renderKeys(); }

  /* The song list: the same rows as Spartiti, in the running order. */
  function renderList(songs) {
    list = songs;
    $('director-list').innerHTML = songs.map((item, index) => `<li>${UI.row({attrs:`href="#/direttore/${encodeURIComponent(item.id)}"`, number:index + 1, song:item,
      meta:UI.clock(item.performance.duration * 60 / (item.tempo || 96))})}</li>`).join('');
    mark();
  }
  function mark() {
    $('director-list').querySelectorAll('.song-row').forEach(row => row.toggleAttribute('aria-current', !!current && row.getAttribute('href') === `#/direttore/${encodeURIComponent(current.id)}`));
  }

  /* One song: every song starts in its printed key. Previous and next replace the page in the
     history, so the back gesture returns to the list. */
  function open(song) {
    if (song !== current) { current = song; shift = 0; }
    const index = list.indexOf(song);
    $('director-title').textContent = song.title;
    $('director-place').textContent = t('stepOf', {n:index + 1, total:list.length});
    $('director-plan').innerHTML = plan(song).map(line => `<li class="plan-${line.section === 'verse' ? 'verse' : 'section'}">
      <span class="plan-mark">${UI.esc(line.mark)}</span><span class="plan-words">${UI.esc(line.words)}</span></li>`).join('');
    const go = step => { const next = list[index + step]; if (next) location.replace(`#/direttore/${encodeURIComponent(next.id)}`); };
    $('director-previous').disabled = index <= 0; $('director-previous').onclick = () => go(-1);
    $('director-next').disabled = index >= list.length - 1; $('director-next').onclick = () => go(1);
    for (const [id, step] of [['director-previous', -1], ['director-next', 1]]) {
      const other = list[index + step];
      $(id).setAttribute('aria-label', other ? `${t(step < 0 ? 'previousSong' : 'nextSong')}: ${other.title}` : t(step < 0 ? 'previousSong' : 'nextSong'));
      $(id).querySelector('.dir-song').textContent = other ? other.title : '';
    }
    renderTranspose(); renderKeys(); mark();
  }

  $('director-down').onclick = () => setShift(shift - 1);
  $('director-up').onclick = () => setShift(shift + 1);
  return {renderList, open, get song() { return current; }};
})();
