# Debridio と併せて DMM Cast を試してみる {#try-dmm-cast-alongside-debridio}

もしタイトルを開いたときにDebridioでストリームを探しているなら、DMM Castを試す間もインストールしたままにしておいてください。Castを使うと、DMMで特定のリリースを選び、それをStremioで再び見つけられます。Debridioがストリームを返さなくなった場合でも、自動検索には動作する検索（ディスカバリー）用アドオンが引き続き必要です。

以下の例では、PremiumizeとStremio Webを使っています。Nuvioを使っている場合は、設定を変更する前に、お使いのバージョンがStremioアドオンに対応しているかを確認してください。

| やりたいこと | 担当するもの |
| --- | --- |
| タイトルを閲覧して再生を押す | 今お使いのプレーヤーをそのまま使います。 |
| タイトルを開いたときにリリースを自動で見つける | 検索（ディスカバリー）用のスクレイパーアドオンを動作する状態で残します。Castは追加のストリームを提供できる場合がありますが、プレーヤーの中からDMMを検索するわけではありません。 |
| 特定のリリースを選ぶ | DMMで検索し、リリースを選んで**Cast**を押します。 |
| ファイルをストリーミングする | ファイルはプロバイダーが提供します。そのアカウントを有効な状態に保ってください。 |

## まずは1つのプロバイダーで試す {#try-one-provider-first}

1. [プロバイダー一覧とインストール手順](../dmm/stremio.md#set-it-up)を開きます。お使いのプロバイダーが Premiumize なら **Premiumize** を選びます。サービスごとに専用のアドオンがあります。プライベートなアドオンのアドレスは、スクリーンショットやメッセージに含めないでください。
2. プロバイダーのページで **Install (web)** を選び、次に Stremio Web で **Install** を選びます。
3. DMM で、再生する権利のある映画を開きます。Premiumize で既に利用できるリリースを選び、**Cast (PM)** を押します。
4. Stremio で同じ映画を開きます。ストリームの中から **DMM Cast PM (Yours)** を探します。設定を変更する前に、再生とシークを試してください。シリーズの場合は、シーズン番号とエピソード番号も確認してください。

![プライベートアドレスを隠した Premiumize Cast ページ](../assets/dmm-stremio/01-dmm-cast-page.webp)

![DMM で Cast (PM) を使ってリリースを選ぶ](../assets/dmm-stremio/03-dmm-cast-button.webp)

![Stremio のストリーム一覧に表示されたキャスト](../assets/dmm-stremio/04-stremio-streams.webp)

## 結果を確認する {#check-the-result}

- **Cast のショートカットしか表示されない。** DMM でタイトルを開き、リリースを Cast してください。DMM に適したリリースがない場合は、ディスカバリーアドオンを試してください。
- **ライブラリの行が表示されない。** Stremio の Board で、キャスト用の **DMM PM Movies** と **DMM PM TV Shows**、アカウント内のファイル用の **DMM PM Library** を探してください。**Without catalogs** を選んだ場合でも、ストリームは動作します。行を表示させたい場合は、通常のインストール方法を使ってください。
- **再生に失敗する。** 同じファイルをプロバイダーから直接再生してみてください。それでも失敗する場合は、アドオンを変更する前にアカウントとファイルを確認してください。そのプロバイダーで再生できるなら、アドオンがそのプロバイダー用かどうかを確認し、[Cast のトラブルシューティング](../dmm/stremio.md)を参照してください。

試用をやめるには、プレイヤーにインストールされている、そのプロバイダー用の DMM Cast アドオンだけを削除してください。プロバイダーのライブラリにあるファイルはそのまま残してください。Cast と別のスクレイパーは一緒に使うこともできます。

## Resumo em português

Mantenha o Debridio ou outro addon de busca enquanto testa o DMM Cast no Stremio. Se você usa Premiumize, escolha esse provedor no DMM e instale o DMM Cast. Mantenha o endereço do addon em segredo. No DMM, escolha uma versão disponível e clique em **Cast (PM)**. Abra o título no player e teste a opção **(Yours)** com um filme e um episódio. Para desfazer o teste, remova apenas o addon do player. Os arquivos continuam na conta do provedor.
