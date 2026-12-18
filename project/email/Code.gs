/**
 * Elephant Walk – booking emails
 * Runs inside the elephantwalk.onme@gmail.com Google account (script.google.com).
 *
 * When someone books on Cal.com, Cal.com calls this script. The script then:
 *   1. emails the client a branded "request received" message, and
 *   2. saves a branded approval email to Gmail Drafts, addressed to the client,
 *      for you to edit and send once you have confirmed the booking in Cal.com.
 *
 * Setup: see the steps in the chat / product document.
 */

// ---- Settings you can change -------------------------------------------
var SECRET    = 'SET-IN-APPS-SCRIPT-ONLY'; // real key lives only in the deployed script; must match ?key= in the Cal.com webhook URL // must match ?key= in the Cal.com webhook URL
var FROM_NAME = 'Elephant Walk';
var TIMEZONE  = 'Asia/Singapore';
var SITE      = 'https://elephantwalk.vercel.app';
var LOGO      = 'https://elephantwalk.vercel.app/email/logo.png';
var INSTAGRAM = 'https://www.instagram.com/elephantwalk.sg/';
var FACEBOOK  = 'https://www.facebook.com/elephantwalk.sg';
// -------------------------------------------------------------------------

function doPost(e) {
  try {
    if (!e || !e.parameter || e.parameter.key !== SECRET) return reply_('forbidden');
    var body = JSON.parse(e.postData.contents);
    var b = bookingFrom_(body.payload || body);
    if (!b.email) return reply_('no attendee');

    if (body.triggerEvent === 'BOOKING_REQUESTED' || body.triggerEvent === 'BOOKING_CREATED') {
      // Avoid sending twice for the same booking (Cal.com may retry).
      var props = PropertiesService.getScriptProperties();
      var seenKey = 'done_' + (b.uid || b.email + b.start);
      if (props.getProperty(seenKey)) return reply_('already handled');
      props.setProperty(seenKey, new Date().toISOString());

      GmailApp.sendEmail(b.email, requestSubject_(b), requestText_(b),
        { name: FROM_NAME, htmlBody: requestHtml_(b) });
      GmailApp.createDraft(b.email, approvalSubject_(b), approvalText_(b),
        { name: FROM_NAME, htmlBody: approvalHtml_(b) });
    }
    return reply_('ok');
  } catch (err) {
    console.error(err);
    return reply_('error');
  }
}

function doGet() { return reply_('Elephant Walk booking emails are running.'); }

function reply_(msg) { return ContentService.createTextOutput(msg); }

// ---- Read the Cal.com booking -------------------------------------------
function bookingFrom_(p) {
  var a = (p.attendees && p.attendees[0]) || {};
  var r = p.responses || {};
  var notes = String(p.additionalNotes || (r.notes && r.notes.value) || '');
  var pick = function (label) {
    var m = notes.match(new RegExp('^' + label + ':\\s*(.*)$', 'mi'));
    return m ? m[1].trim() : '';
  };
  var start = p.startTime ? new Date(p.startTime) : null;
  var end = p.endTime ? new Date(p.endTime) : null;
  var mins = start && end ? Math.round((end - start) / 60000) : (p.length || '');
  var location = typeof p.location === 'string' ? p.location : '';
  if (r.location && r.location.value && r.location.value.optionValue) location = r.location.value.optionValue;
  var fullName = a.name || (r.name && (r.name.value || r.name)) || '';
  return {
    uid: p.uid || p.bookingId || '',
    name: String(fullName),
    first: String(fullName).split(' ')[0] || 'there',
    email: a.email || (r.email && r.email.value) || '',
    start: start,
    day: start ? Utilities.formatDate(start, TIMEZONE, 'EEEE d MMMM yyyy') : 'to be confirmed',
    shortDay: start ? Utilities.formatDate(start, TIMEZONE, 'EEE d MMM') : '',
    time: start ? Utilities.formatDate(start, TIMEZONE, 'h:mm a') + (end ? ' – ' + Utilities.formatDate(end, TIMEZONE, 'h:mm a') : '') : '',
    mins: mins,
    area: pick('Area'),
    address: location,
    mobile: pick('Mobile / WhatsApp')
  };
}

// ---- Shared pieces --------------------------------------------------------
function esc_(s) {
  return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function shell_(preheader, inner) {
  return '' +
  '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
  '<meta name="color-scheme" content="light only"><title>Elephant Walk</title></head>' +
  '<body style="margin:0;padding:0;background:#F3F1EA;">' +
  '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">' + esc_(preheader) + '</div>' +
  '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F3F1EA;"><tr><td align="center" style="padding:28px 12px;">' +
  '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FAFAF7;border:1px solid #E4E4DE;">' +
  '<tr><td style="padding:28px 36px 20px;border-bottom:1px solid #161616;">' +
  '<a href="' + SITE + '" style="text-decoration:none;"><img src="' + LOGO + '" width="200" alt="Elephant Walk" style="display:block;border:0;width:200px;height:auto;"></a></td></tr>' +
  inner +
  '<tr><td style="padding:22px 36px 28px;background:#161616;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:20px;color:#D6D6D0;">' +
  'Elephant Walk · Traditional, strictly non-sexual Thai massage · Singapore<br>' +
  '<a href="' + SITE + '" style="color:#F0C2BE;">Website</a> &nbsp;·&nbsp; ' +
  '<a href="' + INSTAGRAM + '" style="color:#F0C2BE;">Instagram</a> &nbsp;·&nbsp; ' +
  '<a href="' + FACEBOOK + '" style="color:#F0C2BE;">Facebook</a></td></tr>' +
  '</table></td></tr></table></body></html>';
}

function eyebrow_(t) {
  return '<div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:bold;letter-spacing:2px;text-transform:uppercase;color:#9E2B25;margin:0 0 10px;">' + esc_(t) + '</div>';
}

function h1_(t) {
  return '<h1 style="margin:0 0 14px;font-family:Georgia,\'Times New Roman\',serif;font-weight:normal;font-size:34px;line-height:38px;color:#161616;">' + t + '</h1>';
}

function p_(t) {
  return '<p style="margin:0 0 14px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;color:#3A3A36;">' + t + '</p>';
}

function details_(b, title) {
  var row = function (k, v) {
    return v ? '<tr><td style="padding:7px 0;width:110px;vertical-align:top;font-family:Arial,Helvetica,sans-serif;font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5A5A54;">' + k + '</td>' +
      '<td style="padding:7px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:22px;color:#161616;">' + esc_(v) + '</td></tr>' : '';
  };
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 22px;border-left:3px solid #9E2B25;background:#FFFFFF;">' +
    '<tr><td style="padding:16px 20px;">' +
    '<div style="font-family:Georgia,serif;font-size:19px;color:#161616;margin:0 0 6px;">' + esc_(title) + '</div>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' +
    row('Date', b.day) + row('Time', b.time) + row('Length', b.mins ? b.mins + ' minutes' : '') +
    row('Where', b.address || b.area) +
    '</table></td></tr></table>';
}

function list_(items) {
  return '<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 18px;">' + items.map(function (t) {
    return '<tr><td style="vertical-align:top;padding:4px 10px 4px 0;font-family:Georgia,serif;font-size:16px;color:#9E2B25;">—</td>' +
      '<td style="padding:4px 0;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#3A3A36;">' + t + '</td></tr>';
  }).join('') + '</table>';
}

function section_(html) { return '<tr><td style="padding:30px 36px 14px;">' + html + '</td></tr>'; }

// ---- 1. Request received (sent automatically) -----------------------------
function requestSubject_(b) {
  return 'We\'ve received your Thai massage request' + (b.shortDay ? ' for ' + b.shortDay : '');
}

function requestHtml_(b) {
  return shell_('Your request is in. I\'ll confirm your slot by email soon.', section_(
    eyebrow_('Request received') +
    h1_('Thank you, ' + esc_(b.first) + '.') +
    p_('Your Thai massage request is in. Slots are first come, first served, and I confirm each one personally, so you\'ll hear from me by email soon.') +
    details_(b, 'Your requested session') +
    '<div style="font-family:Georgia,serif;font-size:20px;color:#161616;margin:4px 0 8px;">Before your session</div>' +
    list_([
      'Have your own mat or bed, a clean sheet and a pillow ready. For hygiene, I bring none of my own.',
      'Wear loose, comfortable clothes. The massage is done fully clothed, with no oil.',
      'Eat lightly in the hour before, and keep some water nearby.'
    ]) +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 22px;background:#F7E4E2;"><tr><td style="padding:16px 20px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#701C18;">' +
    '<strong>No fee.</strong> After your massage I\'ll share a charity, and you give whatever you like.</td></tr></table>' +
    p_('Need to change something? Just reply to this email.') +
    '<p style="margin:18px 0 10px;font-family:Georgia,serif;font-size:17px;color:#161616;">Slow, solid and steady,<br><span style="color:#9E2B25;font-style:italic;">Elephant Walk</span></p>'
  ));
}

function requestText_(b) {
  return 'Thank you, ' + b.first + '.\n\n' +
    'Your Thai massage request is in. I confirm each slot personally, so you\'ll hear from me by email soon.\n\n' +
    'Date: ' + b.day + '\nTime: ' + b.time + '\nLength: ' + b.mins + ' minutes\nWhere: ' + (b.address || b.area) + '\n\n' +
    'Before your session:\n- Have your own mat or bed, a clean sheet and a pillow ready.\n- Wear loose, comfortable clothes (fully clothed, no oil).\n- Eat lightly in the hour before.\n\n' +
    'No fee. After your massage I\'ll share a charity, and you give whatever you like.\n\n' +
    'Need to change something? Just reply to this email.\n\nElephant Walk\n' + SITE;
}

// ---- 2. Approval (saved as a Gmail draft for you to edit and send) --------
function approvalSubject_(b) {
  return 'Confirmed: your Thai massage' + (b.shortDay ? ' on ' + b.shortDay : '');
}

function approvalHtml_(b) {
  return shell_('Your Thai massage is confirmed. Here is everything you need.', section_(
    eyebrow_('Booking confirmed') +
    h1_('See you soon, ' + esc_(b.first) + '.') +
    p_('Your Thai massage is confirmed. I\'m looking forward to it.') +
    '<p style="margin:0 0 16px;padding:10px 14px;background:#FFF6D6;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#5A4A00;">[Add a personal note here, or delete this line.]</p>' +
    details_(b, 'Your session') +
    '<div style="font-family:Georgia,serif;font-size:20px;color:#161616;margin:4px 0 8px;">On the day</div>' +
    list_([
      'I\'ll arrive about 5 minutes early so we can start on time.',
      'Please have your own mat or bed, a clean sheet and a pillow ready.',
      'Wear loose, comfortable clothes. No oil is used.',
      'Tell me about any pain, injuries or areas to avoid before we begin.',
      'If anything has changed with your health since you booked, please let me know before the day.'
    ]) +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 22px;background:#F7E4E2;"><tr><td style="padding:16px 20px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#701C18;">' +
    '<strong>No fee.</strong> After your massage I\'ll share the charity, and you give whatever you like, directly to them.</td></tr></table>' +
    p_('Need to reschedule or cancel? Reply to this email as early as you can, so the slot can go to someone else.') +
    '<p style="margin:18px 0 10px;font-family:Georgia,serif;font-size:17px;color:#161616;">Warm regards,<br>Sankar<br><span style="color:#9E2B25;font-style:italic;">Elephant Walk</span></p>'
  ));
}

function approvalText_(b) {
  return 'See you soon, ' + b.first + '.\n\nYour Thai massage is confirmed.\n\n' +
    'Date: ' + b.day + '\nTime: ' + b.time + '\nLength: ' + b.mins + ' minutes\nWhere: ' + (b.address || b.area) + '\n\n' +
    'On the day:\n- I\'ll arrive about 5 minutes early.\n- Have your own mat or bed, a clean sheet and a pillow ready.\n- Wear loose, comfortable clothes. No oil is used.\n- Tell me about any pain, injuries or areas to avoid.\n\n' +
    'No fee. After your massage I\'ll share the charity, and you give whatever you like.\n\n' +
    'Need to reschedule or cancel? Reply to this email.\n\nWarm regards,\nSankar\nElephant Walk\n' + SITE;
}

// ---- Test: run this once from the editor to see both emails in your inbox --
function sendTestToMe() {
  var me = Session.getActiveUser().getEmail();
  var now = new Date(Date.now() + 3 * 864e5);
  var b = bookingFrom_({
    uid: 'test-' + Date.now(),
    startTime: now.toISOString(),
    endTime: new Date(now.getTime() + 90 * 60000).toISOString(),
    attendees: [{ name: 'Test Client', email: me }],
    additionalNotes: 'Mobile / WhatsApp: +65 9123 4567\nArea: Tampines\nHealth check:\nNone'
  });
  GmailApp.sendEmail(me, '[TEST] ' + requestSubject_(b), requestText_(b), { name: FROM_NAME, htmlBody: requestHtml_(b) });
  GmailApp.createDraft(me, '[TEST] ' + approvalSubject_(b), approvalText_(b), { name: FROM_NAME, htmlBody: approvalHtml_(b) });
}
