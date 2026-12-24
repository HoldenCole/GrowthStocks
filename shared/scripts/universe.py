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
 'MDA':  ('MDA Space', 1857047, 'a/TSX-MDA', 'CAD', 'ITA'),  # TSX line in C$; IFRS filer, no XBRL statements
 'AVAV': ('AeroVironment', 1368622, 's/AVAV', 'USD', 'ITA'),
 'CAI':  ('Caris Life Sciences', 2019410, 's/CAI', 'USD', 'XBI'),
 'BEAM': ('Beam Therapeutics', 1745999, 's/BEAM', 'USD', 'XBI'),
}
EXTRA_CIK = {'IRDM': 1418819}
INDEX = {'IWM': 'e/IWM', 'SPY': 'e/SPY', 'ITA': 'e/ITA', 'XBI': 'e/XBI', 'XME': 'e/XME'}
PEERS = {'FLY':'Firefly Aerospace','RDW':'Redwire','YSS':'York Space Systems','VSAT':'Viasat','GSAT':'Globalstar','ASTS':'AST SpaceMobile','BKSY':'BlackSky','SPIR':'Spire Global','KTOS':'Kratos','AVAV':'AeroVironment','KRMN':'Karman','VOYG':'Voyager Technologies','SPCX':'SpaceX','MRCY':'Mercury Systems','LHX':'L3Harris','LMT':'Lockheed Martin',
 'BEAM':'Beam Therapeutics','NTLA':'Intellia','EDIT':'Editas','VRTX':'Vertex','COHR':'Coherent','IPGP':'IPG Photonics','TDY':'Teledyne','OPTX':'Syntec Optics','LUMN':'Lumen',
 'CW':'Curtiss-Wright','HWM':'Howmet','GEV':'GE Vernova','SMR':'NuScale','OKLO':'Oklo','CCJ':'Cameco','LEU':'Centrus','HII':'Huntington Ingalls','GD':'General Dynamics',
 'PACB':'PacBio','TXG':'10x Genomics','DHR':'Danaher','A':'Agilent','TMO':'Thermo Fisher','BRKR':'Bruker','RGEN':'Repligen','ABCL':'AbCellera','TEM':'Tempus AI','NTRA':'Natera','GH':'Guardant Health',
 'USAR':'USA Rare Earth','UUUU':'Energy Fuels','CRML':'Critical Metals','ALB':'Albemarle','FCX':'Freeport','DRS':'Leonardo DRS','ESLT':'Elbit Systems','ONDS':'Ondas','RCAT':'Red Cat'}
