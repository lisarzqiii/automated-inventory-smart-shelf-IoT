// Script Properties yang wajib diisi: DEVICE_TOKEN, BOT_TOKEN, CHAT_ID
const prop = k => PropertiesService.getScriptProperties().getProperty(k);

function doPost(e) {
  const d = JSON.parse(e.postData.contents);
  if (d.token !== prop('DEVICE_TOKEN')) return ContentService.createTextOutput('ditolak');
  const ss = SpreadsheetApp.getActive();
  const m = ss.getSheetByName('Master').getDataRange().getValues().find(r => r[0] === d.sku);
  if (!m) return ContentService.createTextOutput('SKU tidak dikenal');
  const safety = m[7], rop = m[8];
  const status = d.jumlah <= safety ? 'Critical' : d.jumlah <= rop ? 'Reorder' : 'Safe';
  ss.getSheetByName('Log').appendRow(
    [new Date(), d.sku, m[1], m[2], 'SENSOR', d.ubah, d.berat, d.jumlah, rop, safety, status]);
  return ContentService.createTextOutput('ok');
}

// Pasang trigger berbasis waktu (tiap jam)
function cekStok() {
  const data = SpreadsheetApp.getActive()
    .getSheetByName('Stok_Terkini').getDataRange().getValues().slice(1);
  const pesan = data.filter(r => r[5] && r[5] !== 'Safe')
    .map(r => `${r[5]}: ${r[1]} sisa ${r[2]} (ROP ${r[4]})`).join('\n');
  if (!pesan) return;
  UrlFetchApp.fetch(`https://api.telegram.org/bot${prop('BOT_TOKEN')}/sendMessage`, {
    method: 'post', payload: { chat_id: prop('CHAT_ID'), text: pesan }
  });
}
