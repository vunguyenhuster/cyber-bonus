from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

out='Answers.docx'
doc=Document()
sec=doc.sections[0]
sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.8); sec.right_margin=Inches(.8)
styles=doc.styles
styles['Normal'].font.name='Aptos'; styles['Normal'].font.size=Pt(10.5)
styles['Heading 1'].font.name='Aptos Display'; styles['Heading 1'].font.size=Pt(15); styles['Heading 1'].font.color.rgb=RGBColor(0,91,155)
styles['Title'].font.name='Aptos Display'; styles['Title'].font.size=Pt(24); styles['Title'].font.color.rgb=RGBColor(198,20,40)

title=doc.add_paragraph(style='Title'); title.alignment=WD_ALIGN_PARAGRAPH.CENTER; title.add_run('Double Ratchet Chat Lab — Answers')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('IT4010E · Introduction to Cryptography and Security'); r.bold=True
p=doc.add_paragraph('AI-assisted draft. Please review the interpretation and benchmark limitations before submission.'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER

answers=[
('1. DH ratchet once every ten messages', 'Yes, a passive eavesdropper who never steals a key should still be unable to distinguish properly encrypted messages from random, assuming the encryption and KDF are secure and nonces are used correctly. The symmetric ratchet derives a fresh message key for each message, so sending several messages between DH steps does not by itself reveal plaintext. Less frequent DH steps do mean fewer fresh DH contributions and therefore less frequent break-in recovery after a compromise.'),
('2. Never change DH keys', 'If the symmetric ratchet continues and old chain/message keys are erased, it can still provide forward secrecy for past messages on a chain. But without new DH contributions, an attacker who steals current chain/root state may be able to derive future keys; break-in recovery is lost. If the same DH material is retained indefinitely, compromise can also expose more session state.'),
('3. Longest sending chains', 'Alice sends messages 1 and 2 consecutively, so her maximum sending-chain length is 2. Bob sends messages 3 and 5, with Alice’s message 4 between them. When Bob receives Alice’s message 4, the DH ratchet creates a new sending chain for Bob; message 5 is the first message on that new chain. Thus Bob also sends at most 2 messages across his sending-chain sequence in this conversation, but only one message is sent in each individual Bob chain. State this distinction if “chain length” is being used to mean an uninterrupted run before a peer response.'),
('4. Locker-code compromise scenario', 'This is forward secrecy. Alice’s receiving chain advances after messages, and old message keys are deleted. Stealing Alice’s current state just before she sends message 4 does not recover the erased key that was used to decrypt Bob’s earlier locker-code message 3. Deleting that message from the UI is not itself the cryptographic protection.'),
('5. Government access risks', 'Criminals may avoid the monitored application, use another encryption tool, or exchange information offline, so government access may not reach their communications. For ordinary users, the government key and key-escrow mechanism become high-value targets: compromise or abuse could enable broad message decryption and surveillance, weakening confidence in end-to-end privacy.'),
]
for heading,body in answers:
    doc.add_heading(heading,level=1); doc.add_paragraph(body)

doc.add_heading('6. ECDSA and RSA signatures',level=1)
doc.add_paragraph('The supplied src/question_6_code.py was run once with Python 3.12.6 and the available PyCryptodome 3.20.0. The captured output is in question6-benchmark.txt.')
t=doc.add_table(rows=1,cols=5); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Light Shading Accent 1'
for c,txt in zip(t.rows[0].cells,['Algorithm','Key generation','Signing','Signature length','Verification']): c.text=txt
for row in [('ECDSA P-384','1.74 ms','2.50 ms','96 bytes','2.43 ms'),('RSA-4096 PSS','1204.53 ms','20.33 ms','512 bytes','1.80 ms')]:
    cells=t.add_row().cells
    for c,txt in zip(cells,row): c.text=txt
for row in t.rows:
    for cell in row.cells: cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
doc.add_paragraph('In this one run ECDSA key generation and signing were faster and the signature was shorter; RSA verification was slightly faster. These algorithms/parameters have different security levels (P-384 vs RSA-4096), so this is not an equal-security comparison. Results are noisy and depend on the machine/runtime; do not treat them as universal performance claims.')

doc.save(out)
check=Document(out)
assert len(check.tables)==1 and len(check.tables[0].rows)==3
text='\n'.join(p.text for p in check.paragraphs)
for phrase in ['forward secrecy','break-in recovery','RSA-4096 PSS']:
    assert phrase.lower() in (text+' '+check.tables[0].cell(2,0).text).lower()
print('SAVED',out,'paragraphs',len(check.paragraphs),'table_rows',len(check.tables[0].rows))
