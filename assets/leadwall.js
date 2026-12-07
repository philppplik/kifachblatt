(function(){
  // Set the backend base URL in <meta name="kfb-lw-api" content="https://..."> or window.KFB_LW_API.
  var m=document.querySelector('meta[name="kfb-lw-api"]'),API=(window.KFB_LW_API||(m&&m.content)||'https://daily-hob-newsletter.vercel.app/lw').replace(/\/$/,'');
  var KEY='kfb-lw-k',DAYS=365;
  function get(key){try{var r=JSON.parse(localStorage.getItem(key||KEY)||'null');if(r&&r.exp>Date.now())return r.k}catch(e){}return null}
  function set(k,key){try{localStorage.setItem(key||KEY,JSON.stringify({k:k,exp:Date.now()+DAYS*864e5}))}catch(e){}}
  var DAILY_KEY='kfb-lw-daily-k';
  function dailyKey(){return get(DAILY_KEY)||get()}
  var path=location.pathname.replace(/\/$/,'').replace(/\.html$/,'');
  var query=new URLSearchParams(location.search);
  function checkedDate(d){
    if(!d||!/^\d{4}-\d{2}-\d{2}$/.test(d))return '';
    var day=new Date(d+'T00:00:00Z');return !isNaN(day.getTime())&&day.toISOString().slice(0,10)===d?d:'';
  }
  var wanted=checkedDate(query.get('d')), invalidDate=query.has('d')&&!wanted;
  function pdf(k,d){return API+'/api/pdf?k='+encodeURIComponent(k)+(d?'&d='+d:'');}
  function markDate(el,d){
    if(!d)return;
    var notice=document.createElement('p');notice.textContent='Gewählte Ausgabe: '+d.split('-').reverse().join('.');
    el.prepend(notice);
  }
  function showUnavailable(form){
    var box=document.createElement('p');box.setAttribute('role','status');
    box.textContent=wanted?'Diese Ausgabe ist gerade nicht verfügbar. ':'Diese PDF-Ausgabe ist gerade nicht verfügbar. ';
    var a=document.createElement('a');a.href='/berichte#archiv';a.textContent='Andere Ausgabe wählen';
    box.append(a);form.insertAdjacentElement('beforebegin',box);form.hidden=true;
  }

  // 1) Report breakers: remembered subscribers go straight to the PDF, everyone else to the sign-up page.
  document.querySelectorAll('a[href="/tagesbericht-anmelden"]:not(.lw-go),a[href^="/tagesbericht-anmelden?d="]').forEach(function(a){
    var k=dailyKey(), url=new URL(a.href,location.href), day=checkedDate(url.searchParams.get('d'));
    if(k&&API&&(!url.searchParams.has('d')||day))a.href=pdf(k,day);
  });
  // 2) Sign-up form
  var f=document.getElementById('lw-form');
  var daily=!!f&&(f.getAttribute('data-ep')||'subscribe')==='subscribe';
  if(daily&&(invalidDate||query.get('e')==='nopdf')){showUnavailable(f);return;}
  if(daily){
    markDate(f,wanted);
    var known=dailyKey(), first=f.querySelector('label');
    if(known&&API){
      var a=document.createElement('a');a.className='lw-go';a.href=pdf(known,wanted);a.textContent=wanted?'Gewählte Ausgabe herunterladen':'Aktuelle Ausgabe herunterladen';
      var row=document.createElement('p');row.appendChild(a);f.insertBefore(row,first);
    }
    var restore=document.createElement('button');restore.type='submit';restore.id='lw-restore';restore.className='lw-go';restore.textContent='Schon angemeldet? Zugangslink anfordern';
    var restoreRow=document.createElement('p');restoreRow.appendChild(restore);f.insertBefore(restoreRow,document.getElementById('lw-msg'));
  }
  if(f)f.addEventListener('submit',function(e){e.preventDefault();var msg=document.getElementById('lw-msg'),b=f.querySelector('button[type=submit]:not(#lw-restore)'),recover=daily&&e.submitter===restore;
    if(b.disabled)return;
    function busy(value){b.disabled=value;if(restore)restore.disabled=value;}
    function show(t,err){msg.hidden=false;msg.className='lw-msg'+(err?' lw-err':'');msg.textContent=t}
    var em=f.email.value.trim();
    if(!/^\S+@\S+\.\S{2,}$/.test(em))return show('Bitte gib eine gültige E-Mail-Adresse ein.',1);
    if(!recover&&!f.consent.checked)return show('Bitte stimme dem Erhalt des Tagesberichts per E-Mail zu (Checkbox).',1);
    if(!API)return show('Die Anmeldung ist noch nicht freigeschaltet.',1);
    busy(true);
    fetch(API+'/api/'+(f.getAttribute('data-ep')||'subscribe'),{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(recover?{email:em,restore:true,website:f.website.value,d:wanted||undefined}:{email:em,consent:true,nl:!!(f.nl&&f.nl.checked),website:f.website.value,d:daily?(wanted||undefined):undefined})})
      .then(function(r){return r.json()}).then(function(j){busy(false);
        if(j.ok){var ep=f.getAttribute('data-ep');show(ep==='tksub'||ep==='atlassub'?'Fast geschafft: Wir haben dir eine E-Mail geschickt. Bitte klicke auf den Link darin (auch im Spam-Ordner nachsehen), dann kannst du '+(ep==='atlassub'?'das Datenpaket':'das Toolkit')+' herunterladen.':'Prüfe dein E-Mail-Postfach und den Spam-Ordner. Wenn ein neuer Link erforderlich ist, bekommst du ihn per E-Mail.');}
        else show('Das hat nicht geklappt. Bitte prüfe die Eingaben.',1)})
      .catch(function(){busy(false);show('Verbindungsfehler. Bitte versuche es später erneut.',1)});
  });
  // 2b) Toolkit page: remembered subscribers get the download link directly.
  var kn=document.getElementById('tk-known');if(kn){var kk=get();if(kk){kn.hidden=false;kn.querySelector('a').href=API+'/api/tkdl?k='+encodeURIComponent(kk)}}
  // 2c) Toolkit confirmation page
  if(path==='/toolkit-bestaetigt'){
    var th=/[#&]k=([^&]+)/.exec(location.hash),tok=document.getElementById('lw-ok'),tbad=document.getElementById('lw-bad');
    if(th&&API){var tk=decodeURIComponent(th[1]);history.replaceState(null,'',location.pathname);tok.hidden=false;document.getElementById('lw-dl').href=API+'/api/tkdl?k='+encodeURIComponent(tk);
      document.getElementById('lw-keep').addEventListener('click',function(){set(tk);location.href=API+'/api/tkdl?k='+encodeURIComponent(tk)});
    }else tbad.hidden=false;
  }
  // 2d) Atlas data package confirmation page
  if(path==='/atlas-daten-bestaetigt'){
    var ah=/[#&]k=([^&]+)/.exec(location.hash),aok=document.getElementById('lw-ok'),abad=document.getElementById('lw-bad');
    if(ah&&API){var ak=decodeURIComponent(ah[1]);history.replaceState(null,'',location.pathname);aok.hidden=false;document.getElementById('lw-dl').href=API+'/api/atlasdl?k='+encodeURIComponent(ak);
      document.getElementById('lw-keep').addEventListener('click',function(){set(ak);location.href=API+'/api/atlasdl?k='+encodeURIComponent(ak)});
    }else abad.hidden=false;
  }
  // 3) Confirmation page: token comes in the URL fragment; only an active click stores it (Option B).
  if(path==='/tagesbericht-bestaetigt'){
    var params=new URLSearchParams(location.search);
    if(params.get('restore')==='1'){
      var m=/^#r=([A-Za-z0-9._~-]+)$/.exec(location.hash), heading=document.getElementById('lw-h');
      var ok=document.getElementById('lw-ok'),bad=document.getElementById('lw-bad');
      history.replaceState(null,'',location.pathname);
      heading.textContent='Zugang zur Tagesausgabe';
      var dateLabel;
      if(wanted){dateLabel=document.createElement('div');heading.insertAdjacentElement('afterend',dateLabel);markDate(dateLabel,wanted);}
      if(!m||!API){bad.hidden=false;return;}
      var ctl=document.createElement('button');ctl.type='button';ctl.className='lw-go';ctl.textContent='PDF-Zugang öffnen';
      heading.insertAdjacentElement('afterend',ctl);
      ctl.addEventListener('click',function(){
        ctl.disabled=true;
        fetch(API+'/api/confirm?s=restore-kifb',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({token:m[1]})})
          .then(function(r){if(!r.ok)throw Error('expired');return r.json();})
          .then(function(j){
            if(!j.ok||typeof j.k!=='string'||!j.k)throw Error('invalid');
            var selected=checkedDate(j.d)||wanted;
            var dl=document.getElementById('lw-dl');dl.href=pdf(j.k,selected);
            ok.querySelector('p').textContent=selected?'Hier ist deine gewählte Tagesausgabe.':'Hier ist die aktuelle Tagesausgabe.';
            document.getElementById('lw-keep').addEventListener('click',function(){set(j.k,DAILY_KEY);location.href=dl.href;});
            if(dateLabel)dateLabel.remove();
            markDate(ok,selected);ctl.remove();ok.hidden=false;dl.focus();
          }).catch(function(){ctl.remove();bad.hidden=false;});
      });
      return;
    }
    var fragment=new URLSearchParams(location.hash.slice(1)), key=fragment.get('k'), day=checkedDate(fragment.get('d')), ok=document.getElementById('lw-ok'),bad=document.getElementById('lw-bad');
    if(key&&API&&(!fragment.has('d')||day)){var k=key;history.replaceState(null,'',location.pathname);ok.hidden=false;
      var dl=document.getElementById('lw-dl');dl.href=pdf(k,day);
      if(day){ok.querySelector('p').textContent='Hier ist deine gewählte Tagesausgabe.';markDate(ok,day);}
      document.getElementById('lw-keep').addEventListener('click',function(){set(k);location.href=dl.href});
    }else bad.hidden=false;
  }
})();
