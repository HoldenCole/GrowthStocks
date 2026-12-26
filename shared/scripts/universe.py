"""Company list, identifiers and paths. Add a name here to bring it into the pipeline."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT/'shared/data/raw'; PROC = ROOT/'shared/data/processed'
UA = {'User-Agent': 'ResearchClient/1.0'}
U = {  # ticker: (name, CIK, StockAnalysis symbol, currency, theme ETF for relative strength)
 'RKLB': ('Rocket Lab Corp', 1819994, 's/RKLB', 'USD', 'ITA'),
 'PL':   ('Planet Labs PBC', 1836833, 's/PL', 'USD', 'ITA'),
 'LUNR': ('Intuitive Machines', 1844452, 's/LUNR', 'USD', 'ITA'),
 'CRSP': ('CRISPR Therapeutics AG', 1674416, 's/CRSP', 'USD', 'XBI'),
 'ILMN': ('Illumina', 1110803, 's/ILMN', 'USD', 'XBI'),
 'LASR': ('nLIGHT', 1124796, 's/LASR', 'USD', 'ITA'),
 'EOS':  ('Electro Optic Systems', None, 'a/ASX-EOS', 'AUD', 'ITA'),
 'LPTH': ('LightPath Technologies', 889971, 's/LPTH', 'USD', 'ITA'),
 'BWXT': ('BWX Technologies', 1486957, 's/BWXT', 'USD', 'ITA'),
 'TWST': ('Twist Bioscience', 1581280, 's/TWST', 'USD', 'XBI'),
 'MP':   ('MP Materials', 1801368, 's/MP', 'USD', 'XME'),
 # second wave, picked by the owner from screen/shortlist.md
 'CAI':  ('Caris Life Sciences', 2019410, 's/CAI', 'USD', 'XBI'),
 'BEAM': ('Beam Therapeutics', 1745999, 's/BEAM', 'USD', 'XBI'),
 # third wave: frontier picks from screen/frontier/
 'ASTS': ('AST SpaceMobile', 1780312, 's/ASTS', 'USD', 'ITA'),
 'FLY':  ('Firefly Aerospace', 1860160, 's/FLY', 'USD', 'ITA'),
 'VOYG': ('Voyager Technologies', 1788060, 's/VOYG', 'USD', 'ITA'),
 'QNT':  ('Quantinuum', 2110105, 's/QNT', 'USD', 'SPY'),
 'INFQ': ('Infleqtion', 2007825, 's/INFQ', 'USD', 'SPY'),
 'STDN': ('Standard Nuclear', 2086716, 's/STDN', 'USD', 'ITA'),
 'FRVO': ('Fervo Energy', 1853868, 's/FRVO', 'USD', 'SPY'),
 'NTLA': ('Intellia Therapeutics', 1652130, 's/NTLA', 'USD', 'XBI'),
 'SLX':  ('Silex Systems', None, 'a/ASX-SLX', 'AUD', 'ITA'),
 # fourth wave: second search of Japan, South Korea and Europe
 'PRIUA':('Primoco UAV', None, 'a/PRA-PRIUA', 'CZK', 'ITA'),
 'ONWD': ('ONWARD Medical', None, 'a/EBR-ONWD', 'EUR', 'XBI'),
 # fifth wave: the remaining names marked 'maybe' or better on the idea pages
 'DTIL': ('Precision BioSciences', 1357874, 's/DTIL', 'USD', 'XBI'),
 'MOBI': ('Mobia Medical', 1489993, 's/MOBI', 'USD', 'XBI'),
 'ZEAL': ('Zealand Pharma', None, 'a/CPH-ZEAL', 'DKK', 'XBI'),
 '504A': ('Innovacell', None, 'a/TYO-504A', 'JPY', 'XBI'),
 '475040':('StradVision', None, 'a/KOSDAQ-475040', 'KRW', 'SPY'),
 '304360':('S.Biomedics', None, 'a/KOSDAQ-304360', 'KRW', 'XBI'),
 'OCS':  ('Oculis Holding', 1953530, 's/OCS', 'USD', 'XBI'),
 'IMTX': ('Immatics', 1809196, 's/IMTX', 'USD', 'XBI'),
 'XVIVO':('XVIVO Perfusion', None, 'a/STO-XVIVO', 'SEK', 'XBI'),
 '5541': ('Pacific Metals', None, 'a/TYO-5541', 'JPY', 'XME'),
 'AMBQ': ('Ambiq Micro', 1500412, 's/AMBQ', 'USD', 'SPY'),
 'PYC':  ('PYC Therapeutics', None, 'a/ASX-PYC', 'AUD', 'XBI'),
 '464A': ('QPS Holdings', None, 'a/TYO-464A', 'JPY', 'ITA'),
 # sixth wave: third search, US and Australia
 'CU6':  ('Clarity Pharmaceuticals', None, 'a/ASX-CU6', 'AUD', 'XBI'),
 'DXB':  ('Dimerix', None, 'a/ASX-DXB', 'AUD', 'XBI'),
 'AIRO': ('AIRO Group', 1927958, 's/AIRO', 'USD', 'ITA'),
 'NB':   ('NioCorp Developments', 1512228, 's/NB', 'USD', 'XME'),
 'ALLO': ('Allogene Therapeutics', 1737287, 's/ALLO', 'USD', 'XBI'),
 'FDMT': ('4D Molecular Therapeutics', 1650648, 's/FDMT', 'USD', 'XBI'),
 'RNAC': ('Cartesian Therapeutics', 1453687, 's/RNAC', 'USD', 'XBI'),
 'TMDX': ('TransMedics', 1756262, 's/TMDX', 'USD', 'XBI'),
 # seventh wave: fourth search, growing companies that already sell
 'KURN': ('Kuros Biosciences', None, 'a/SWX-KURN', 'CHF', 'XBI'),
 'SEYE': ('Smart Eye', None, 'a/STO-SEYE', 'SEK', 'SPY'),
 'BSL':  ('Basler', None, 'a/ETR-BSL', 'EUR', 'SPY'),
 '098460':('Koh Young Technology', None, 'a/KOSDAQ-098460', 'KRW', 'SPY'),
 'GENO':('General Oceans', None, 'a/OSL-GENO', 'NOK', 'SPY'),
 'AMPX':('Amprius Technologies', 1899287, 's/AMPX', 'USD', 'ITA'),
 'BLLN':('BillionToOne', 2070849, 's/BLLN', 'USD', 'XBI'),
 'LYNX':('Lyntris', 2132582, 's/LYNX', 'USD', 'ITA'),
 'BIOA':('BioAge Labs', 1709941, 's/BIOA', 'USD', 'XBI'),
 'WVE': ('Wave Life Sciences', 1631574, 's/WVE', 'USD', 'XBI'),
 'GERN': ('Geron', 886744, 's/GERN', 'USD', 'XBI'),
 '3993': ('PKSHA Technology', None, 'a/TYO-3993', 'JPY', 'SPY'),
 'DUG':  ('DUG Technology', None, 'a/ASX-DUG', 'AUD', 'SPY'),
 'PARRO':('Parrot', None, 'a/EPA-PARRO', 'EUR', 'ITA'),
 '7777': ('3-D Matrix', None, 'a/TYO-7777', 'JPY', 'XBI'),
 'CDXS': ('Codexis', 1200375, 's/CDXS', 'USD', 'XBI'),
 'ACE':  ('Acusensus', None, 'a/ASX-ACE', 'AUD', 'SPY'),
 '6387': ('SAMCO', None, 'a/TYO-6387', 'JPY', 'SOXX'),
 '6526': ('Socionext', None, 'a/TYO-6526', 'JPY', 'SOXX'),
 'SCTX':('Scribe Therapeutics', 1853921, 's/SCTX', 'USD', 'XBI'),
 'JOBY':('Joby Aviation', 1819848, 's/JOBY', 'USD', 'ITA'),
 'NPCE':('NeuroPace', 1528287, 's/NPCE', 'USD', 'IHI'),
 'LYEL':('Lyell Immunopharma', 1806952, 's/LYEL', 'USD', 'XBI'),
 '237690': ('ST Pharm', None, 'a/KOSDAQ-237690', 'KRW', 'XBI'),
 'KROS': ('Keros Therapeutics', 1664710, 's/KROS', 'USD', 'XBI'),
 'IMCR': ('Immunocore', 1671927, 's/IMCR', 'USD', 'XBI'),
 'PRTA': ('Prothena', 1559053, 's/PRTA', 'USD', 'XBI'),
 'KYTX':('Kyverna Therapeutics', 1994702, 's/KYTX', 'USD', 'XBI'),
 'PRCT':('PROCEPT BioRobotics', 1588978, 's/PRCT', 'USD', 'XBI'),
 # sixth search: larger companies that fell
 'PODD':('Insulet', 1145197, 's/PODD', 'USD', 'XBI'),
 'NVCR':('Novocure', 1645113, 's/NVCR', 'USD', 'XBI'),
 # best left on earlier pages
 'HYLN':('Hyliion', 1759631, 's/HYLN', 'USD', 'SPY'),
 'IPX': ('IperionX', 1898601, 's/IPX', 'USD', 'XME'),
 '368770':('Fiberpro', None, 'a/KOSDAQ-368770', 'KRW', 'ITA'),
}
# currency: (sign before the number, plain name). Rates: Australian dollar from the RBA (rba_fx.csv), the rest from the ECB (ecb_fx.xml); see market.usd
MONEY = {'USD':('$','US dollars'),'AUD':('A$','Australian dollars'),'CAD':('C$','Canadian dollars'),'EUR':('€','euros'),'GBP':('£','pounds'),'CZK':('CZK ','Czech crowns'),'DKK':('DKK ','Danish crowns'),'SEK':('SEK ','Swedish crowns'),
 'NOK':('NOK ','Norwegian crowns'),'CHF':('CHF ','Swiss francs'),'PLN':('PLN ','Polish zlotys'),'JPY':('¥','yen'),'KRW':('₩','won')}
EXTRA_CIK = {'IRDM': 1418819}
INDEX = {'IWM': 'e/IWM', 'SPY': 'e/SPY', 'ITA': 'e/ITA', 'XBI': 'e/XBI', 'XME': 'e/XME'}
PEERS = {'FLY':'Firefly Aerospace','RDW':'Redwire','YSS':'York Space Systems','VSAT':'Viasat','GSAT':'Globalstar','ASTS':'AST SpaceMobile','BKSY':'BlackSky','SPIR':'Spire Global','KTOS':'Kratos','AVAV':'AeroVironment','KRMN':'Karman','VOYG':'Voyager Technologies','SPCX':'SpaceX','MRCY':'Mercury Systems','LHX':'L3Harris','LMT':'Lockheed Martin',
 'BEAM':'Beam Therapeutics','NTLA':'Intellia','EDIT':'Editas','VRTX':'Vertex','COHR':'Coherent','IPGP':'IPG Photonics','TDY':'Teledyne','OPTX':'Syntec Optics','LUMN':'Lumen',
 'CW':'Curtiss-Wright','HWM':'Howmet','GEV':'GE Vernova','SMR':'NuScale','OKLO':'Oklo','CCJ':'Cameco','LEU':'Centrus','HII':'Huntington Ingalls','GD':'General Dynamics',
 'PACB':'PacBio','TXG':'10x Genomics','DHR':'Danaher','A':'Agilent','TMO':'Thermo Fisher','BRKR':'Bruker','RGEN':'Repligen','ABCL':'AbCellera','TEM':'Tempus AI','NTRA':'Natera','GH':'Guardant Health',
 'USAR':'USA Rare Earth','UUUU':'Energy Fuels','CRML':'Critical Metals','ALB':'Albemarle','FCX':'Freeport','DRS':'Leonardo DRS','ESLT':'Elbit Systems','ONDS':'Ondas','RCAT':'Red Cat'}
