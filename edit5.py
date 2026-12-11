
p='canvas_round3.tsx'
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:90]); s=s.replace(a,b)
rep('otherN = D.S.filter((s) => s.sk !== "siyar" && s.v !== "unverified").length, unvN = D.S.filter((s) => s.v === "unverified").length;',
    'otherN = D.S.filter((s) => s.sk !== "siyar").length;')
rep('gridTemplateColumns: narrow ? "repeat(2, minmax(0, 1fr))" : "repeat(4, auto)"','gridTemplateColumns: "repeat(3, auto)"')
rep('[[siyarN, "in Siyar"], [otherN, "other sources"], [unvN, "unverified"], [cityN, "places"]]','[[siyarN, "in Siyar"], [otherN, "other sources"], [cityN, "places"]]')
rep('color: s.v === "unverified" ? RUST : s.sk === "siyar" ? INK2 : "#80642f"','color: s.sk === "siyar" ? INK2 : "#80642f"')
rep('color: selS.sk === "siyar" && selS.v !== "partial" ? "#2d6a5f" : selS.v === "unverified" ? RUST : "#80642f"','color: selS.sk === "siyar" && selS.v !== "partial" ? "#2d6a5f" : "#80642f"')
rep('{selS.sk === "siyar" ? (selS.v === "partial" ? "In Siyar · partly verified" : "Verified in Siyar") : selS.v === "unverified" ? "† Not verified" : selS.v === "partial" ? "‡ Named source · partly verified" : "Named source · verified"}',
    '{selS.sk === "siyar" ? (selS.v === "partial" ? "In Siyar · partly verified" : "Verified in Siyar") : selS.v === "partial" ? "‡ Named source · partly verified" : selS.v === "verified-other" ? "Named source · verified" : ""}')
rep('Ordered by year of death (AH) · ‡ partly verified · † not verified','Ordered by year of death (AH) · ‡ partly verified')
rep('{selS.dn}</div>','{cleanNote(selS.dn)}</div>')
rep('>{selS.sc}</div>','>{cleanCite(selS.sc)}</div>')
rep('{selS.sa + (selS.se ? " — " + selS.se : "")}','{selS.sa + (cleanCite(selS.se) ? (selS.sa ? " — " : "") + cleanCite(selS.se) : "")}')
rep('lineHeight: 1.5 }}>{selS.nt}</div>','lineHeight: 1.5 }}>{cleanNote(selS.nt)}</div>')
rep(' Ten scholars are marked † unverified because the biographies named for them could not be opened. Harar, al-Jāmī’s birthplace, lies just beyond the southern edge of the relief.',
    ' Badīʿ al-Dīn Shāh al-Rāshidī al-Sindī (d. 1416) was added later at the user’s request, from the obituary notice in Majallat al-Bayān, issue 99, p. 110. The map and its relief now extend south to about 4.5° N, so Harar, al-Jāmī’s birthplace, is shown.')
# hide empty note divs
rep('{selS.dn && <div','{cleanNote(selS.dn) && <div')
rep('{selS.sc && <div','{cleanCite(selS.sc) && <div')
rep('{selS.nt && <div','{cleanNote(selS.nt) && <div')
open(p,'w').write(s)
print('ok')
