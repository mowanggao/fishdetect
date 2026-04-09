#coding:utf-8
import os

# 获取当前文件所在目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 图片及视频检测结果保存路径
save_path = os.path.join(BASE_DIR, 'save_data')

# 使用的模型路径（使用绝对路径）
model_path = os.path.join(BASE_DIR, 'models', 'best.pt')


CH_names = names = [
    '海月水母',        # Aurelia aurita
    '颌针鱼',          # Belone belone
    '红鲂鮄',          # Chelidonichthys lucerna
    '金乌鲻',          # Chelon auratus
    '厚唇乌鲻',        # Chelon labrosus
    '海鳗',            # Conger conger
    '岩隆头鱼',        # Ctenolabrus rupestris
    '圆吸盘鱼',        # Cyclopterus lumpus
    '欧洲海鲈',        # Dicentrarchus labrax
    '长蛇鳗',          # Entelurus aequoreus
    '红鲂鮄',          # Eutrigla gurnardus
    '斑点海马',        # Hippocampus guttulatus
    '金鸽鱼',          # Labrus bergylta
    '蓝鸽鱼',          # Labrus mixtus
    '鮟鱇',            # Lophius piscatorius
    '鳕鱼',            # Merlangius merlangus
    '红须鲷',          # Mullus barbatus
    '条纹须鲷',        # Mullus surmuletus
    '星须鲨',          # Mustelus asterias
    '大西洋鳚',        # Parablennius gattorugine
    '欧洲比目鱼',      # Platichthys flesus
    '欧鳎',            # Pleuronectes platessa
    '白姑鱼',          # Pollachius pollachius
    '小塘鳢',          # Pomatoschistus pictus
    '棘刺鳐',          # Raja clavata
    '波鳐',            # Raja undulata
    '鲭鱼',            # Scomber scombrus
    '大菱鲆',          # Scophthalmus maximus
    '小斑猫鲨',        # Scyliorhinus canicula
    '欧洲鳎鱼',        # Solea solea
    '黑海鲷',          # Spondyliosoma cantharus
    '刺狗鲨',          # Squalus acanthias
    '天使鲨',          # Squatina squatina
    '岩隆头鱼',        # Symphodus melops
    '鳕鳚',            # Trisopterus luscus
    '斑点舌鳎'         # Zeugopterus punctatus
]
