# chrome-bookmark-diff

## 概要 (Overview)
2台のPC（メインとサブ）で使用している Google Chrome のブックマークの差分を抽出し、メインPCへ集約するためのサポートスクリプトです。

サブPC（PC2）には保存されているけれど、メインPC（PC1）には保存されていないブックマークを洗い出し、ターミナル上に出力します。

## 特徴 (Features)
* Google Chrome のブックマークファイル（JSON形式）を直接読み込みます。
* フォルダの階層を辿ってすべてのブックマークURLを抽出します。
* メイン環境に不足しているブックマークのタイトルとURLのみをリストアップします。

## 前提条件 (Prerequisites)
* Python 3.x がインストールされていること
* 比較したい2台のPCの Chrome ブックマークファイル（`Bookmarks`）が手元にあること

> **Note:** Chromeのブックマークファイルは通常、拡張子のない `Bookmarks` というファイル名で以下の場所に保存されています。
> * **Windows:** `C:\Users\<ユーザー名>\AppData\Local\Google\Chrome\User Data\Default\Bookmarks`
> * **macOS:** `~/Library/Application Support/Google/Chrome/Default/Bookmarks`

## 使い方 (Usage)

1. このリポジトリをクローンまたはダウンロードします。
2. 2台のPCから取得したブックマークファイルを、スクリプトと同じディレクトリに配置します。
3. `main.py`を開き、`main()` 関数内のファイルパスを実際のファイル名に変更します。

```python
def main():
    # PC1(メイン)のブックマークファイルパスを指定
    pc1_bookmarks_path = r'pc1' 
    # PC2(サブ)のブックマークファイルパスを指定
    pc2_bookmarks_path = r'pc2'