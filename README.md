<table>
  <tr>
    <td>
      <h1>DESENVOLVIMENTO DE UM SISTEMA DE KARAOKÊ BASEADO EM INTELIGÊNCIA ARTIFICIAL: </h1>
      <h2>separação automática de voz e geração de legendas utilizando modelos pré-treinados</h2>
      <p><strong>Raquel Dutra Kotzias</strong><br>
      IFSC - Instituto Federal de Santa Catarina</p>
    </td>
    <td align="right">
      <img src="images/logo-ifsc.png" width="140">
    </td>
  </tr>
</table>
---

# 🇧🇷 Português

## Visão geral

Este repositório contém os códigos desenvolvidos como parte do Trabalho de Conclusão de Curso (TCC) **Desenvolvimento de um Sistema de Karaokê Baseado em Inteligência Artificial: separação automática de voz e geração de legendas utilizando modelos pré-treinados**.

O projeto combina técnicas de separação de fontes musicais e reconhecimento automático de fala para automatizar a criação dos principais elementos necessários para uma faixa de karaokê: uma versão instrumental da música e suas respectivas legendas sincronizadas.

O processamento principal é dividido em duas etapas:

1. **Separação de fontes musicais**, utilizando o modelo **Mel-Band RoFormer** para separar os componentes vocal e instrumental de uma música.
2. **Transcrição e sincronização**, utilizando o modelo **Whisper** para transcrever a faixa vocal separada e gerar as informações necessárias para as legendas sincronizadas.

Além dessas etapas principais, foram desenvolvidos scripts para testes, configuração dos modelos, processamento dos arquivos de áudio e experimentação ao longo do projeto.

### Fluxo simplificado

```text
Arquivo de áudio
       │
       ▼
Mel-Band RoFormer
       │
       ├──────────────► Faixa vocal
       │                    │
       │                    ▼
       │                  Whisper
       │                    │
       │                    ▼
       │             Legenda sincronizada
       │
       └──────────────► Faixa instrumental
                              │
                              ▼
                         Versão karaokê
```

## Conteúdo do repositório

O repositório contém os códigos desenvolvidos especificamente para o TCC, incluindo:

- scripts de teste e experimentação;
- configuração e execução do Mel-Band RoFormer => geração das faixas vocal e instrumental;
- configuração e execução do Whisper => geração de arquivos de legenda no formato `.srt`;
- scripts auxiliares utilizados durante o desenvolvimento e avaliação do sistema.

Para facilitar a visualização dos resultados, também foi incluído um **script complementar para a geração de vídeos**, combinando o áudio instrumental, as legendas sincronizadas e elementos visuais. Esse script não faz parte das etapas principais do processamento, sendo utilizado como recurso auxiliar para apresentação e avaliação dos resultados.

## Separação de fontes musicais

A etapa de separação de fontes utiliza como base a implementação disponibilizada no projeto:

**[Music-Source-Separation-Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)**, desenvolvido por **ZFTurbo**.

O repositório fornece a implementação e os recursos necessários para a execução dos modelos de separação utilizados neste projeto, incluindo o Mel-Band RoFormer.

O checkpoint pré-treinado do Mel-Band RoFormer e o arquivo de configuração utilizados neste projeto são disponibilizados pelo projeto **[Music-Source-Separation-Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)**. O checkpoint não está incluído neste repositório devido ao seu tamanho.

Para executar a separação de fontes, o checkpoint deve ser baixado separadamente e colocado na pasta `model_checkpoint`, localizada na raiz deste projeto.

O arquivo de configuração `.yaml`, disponibilizado na pasta `configs/KimberleyJensen/configs_vocals_mel_band_roformer` do projeto **Music-Source-Separation-Training**, também deve ser baixado e colocado na pasta `model`, criada dentro da pasta `configs` desse repositório.

Os arquivos utilizados neste projeto podem ser obtidos nos seguintes endereços:

- **Arquivo de configuração YAML:** [config_vocals_mel_band_roformer_kj.yaml](https://raw.githubusercontent.com/ZFTurbo/Music-Source-Separation-Training/main/configs/KimberleyJensen/config_vocals_mel_band_roformer_kj.yaml)
- **Checkpoint pré-treinado:** [MelBandRoformer.ckpt](https://huggingface.co/KimberleyJSN/melbandroformer/resolve/main/MelBandRoformer.ckpt)

O código deste repositório contém os scripts desenvolvidos especificamente para configurar, testar e integrar essa implementação ao fluxo proposto no TCC, não reproduzindo integralmente o código do projeto original.

### Obtendo o repositório

Antes de executar os scripts relacionados à separação de fontes, clone o repositório original:

```bash
git clone https://github.com/ZFTurbo/Music-Source-Separation-Training.git
```

O diretório resultante deve ser colocado de acordo com os caminhos utilizados pelos scripts deste repositório.

## Mel-Band RoFormer

O modelo **Mel-Band RoFormer** é utilizado para separar o áudio de entrada em seus componentes vocal e instrumental.

O modelo utiliza uma representação baseada em bandas na escala Mel em conjunto com mecanismos de atenção derivados da arquitetura RoFormer/Transformer. A utilização da escala Mel permite representar o conteúdo espectral de forma relacionada à percepção auditiva humana.

Neste projeto, são utilizados **pesos pré-treinados** para realizar a inferência. O modelo não é treinado do zero como parte deste trabalho.

## Whisper

A faixa vocal separada é utilizada como entrada para o **[Whisper](https://github.com/openai/whisper)**, modelo de reconhecimento automático de fala desenvolvido pela OpenAI.

O Whisper é utilizado para:

- transcrever a letra;
- obter timestamps em nível de palavra;
- gerar informações para a sincronização;
- produzir arquivos de legenda no formato `.srt`.

O modelo **Whisper large-v3** é utilizado neste projeto.

## Arquivos gerados

A etapa de separação de fontes produz dois arquivos principais:

```text
vocals.wav
instrumental.wav
```

- `vocals.wav` — faixa vocal separada pelo Mel-Band RoFormer.
- `instrumental.wav` — faixa instrumental utilizada como base para a versão karaokê.

A faixa vocal é utilizada posteriormente na etapa de transcrição, enquanto a faixa instrumental é utilizada como base de áudio para a versão karaokê.

## Requisitos

Os requisitos variam de acordo com a etapa de processamento.

De forma geral, o projeto utiliza:

- Python;
- PyTorch;
- CUDA, quando disponível, para aceleração por GPU;
- Whisper;
- FFmpeg;
- dependências necessárias para o `Music-Source-Separation-Training`.

Como as etapas de separação e transcrição possuem diferentes configurações de dependências, recomenda-se utilizar ambientes Python separados.

## Organização dos ambientes

Durante o desenvolvimento, foram utilizados ambientes independentes para as etapas de separação de fontes e transcrição, evitando conflitos entre as dependências dos modelos.

Uma representação simplificada é:

```text
Ambiente de separação
└── Mel-Band RoFormer
    └── PyTorch + CUDA

Ambiente de transcrição
└── Whisper
    └── Processamento de áudio
```

## Reprodução do processamento

De forma geral, a execução do processamento segue a seguinte ordem:

1. Configurar o ambiente de separação de fontes.
2. Clonar o `Music-Source-Separation-Training`.
3. Configurar o modelo Mel-Band RoFormer e seus pesos pré-treinados.
4. Executar a separação das fontes.
5. Utilizar a faixa vocal gerada como entrada para o Whisper.
6. Gerar o arquivo de legenda `.srt` sincronizado.
7. Utilizar o script de geração de vídeo quando for necessária uma representação visual do resultado.

As configurações e comandos específicos utilizados nos experimentos estão disponíveis nos respectivos scripts deste repositório.

## Sobre este repositório

Este repositório foi criado como **material complementar ao Trabalho de Conclusão de Curso**.

Seu objetivo é disponibilizar os códigos desenvolvidos durante as etapas de implementação, experimentação e avaliação do sistema, contribuindo para a transparência e a reprodutibilidade do trabalho.

---

# 🇺🇸 English

## Overview

This repository contains the source code developed as part of the Bachelor's Thesis **Development of an Artificial Intelligence-Based Karaoke System: automatic voice separation and subtitle generation using pre-trained models**.

The project combines music source separation and automatic speech recognition techniques to automate the creation of the main elements required for a karaoke track: an instrumental version of a song and its synchronized subtitles.

The main processing pipeline is divided into two stages:

1. **Music source separation**, using the **Mel-Band RoFormer** model to separate the vocal and instrumental components of a song.
2. **Transcription and synchronization**, using the **Whisper** model to transcribe the separated vocal track and generate the information required for synchronized subtitles.

In addition to these main stages, scripts were developed for testing, model configuration, audio processing, and experimentation throughout the project.

### Simplified workflow

```text
Audio file
    │
    ▼
Mel-Band RoFormer
    │
    ├──────────────► Vocal track
    │                    │
    │                    ▼
    │                  Whisper
    │                    │
    │                    ▼
    │             Synchronized subtitles
    │
    └──────────────► Instrumental track
                           │
                           ▼
                     Karaoke version
```

## Repository contents

This repository contains code developed specifically for the TCC, including:

- test and experimental scripts;
- Mel-Band RoFormer configuration and inference scripts;
- vocal and instrumental track processing;
- Whisper configuration and transcription scripts;
- generation of `.srt` subtitle files;
- auxiliary scripts used during development and system evaluation.

For easier visualization of the results, a **supplementary video-generation script** is also included. It combines the instrumental audio, synchronized subtitles, and visual elements. This script is not part of the main processing stages and is provided as an auxiliary resource for presenting and evaluating the results.

## Music source separation

The source separation stage is based on the implementation provided by:

**[Music-Source-Separation-Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)**, developed by **ZFTurbo**.

The repository provides the implementation and resources required to run the source separation models used in this project, including Mel-Band RoFormer.

The pre-trained Mel-Band RoFormer checkpoint and the configuration file used in this project are provided by the **[Music-Source-Separation-Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)** project. The checkpoint is not included in this repository due to its file size.

To run the source separation, the checkpoint must be downloaded separately and placed in the `model_checkpoint` folder located at the root of this project.

The `.yaml` configuration file, provided in the `configs/KimberleyJensen` folder of the **Music-Source-Separation-Training** project, must also be downloaded and placed in the `model` folder created inside the `configs` folder of that repository.

The files used in this project can be obtained from the following locations:

- **YAML configuration file:** [config_vocals_mel_band_roformer_kj.yaml](https://raw.githubusercontent.com/ZFTurbo/Music-Source-Separation-Training/main/configs/KimberleyJensen/config_vocals_mel_band_roformer_kj.yaml)
- **Pre-trained checkpoint:** [MelBandRoformer.ckpt](https://huggingface.co/KimberleyJSN/melbandroformer/resolve/main/MelBandRoformer.ckpt)

The code in this repository contains the scripts specifically developed to configure, test, and integrate that implementation into the workflow proposed in the TCC. It does not reproduce the complete source code of the original project.

### Obtaining the repository

Before running the source separation scripts, clone the original repository:

```bash
git clone https://github.com/ZFTurbo/Music-Source-Separation-Training.git
```

Place the resulting directory according to the paths expected by the scripts in this repository.

## Mel-Band RoFormer

The **Mel-Band RoFormer** model is used to separate the input audio into vocal and instrumental components.

The model uses a representation based on Mel-scale frequency bands together with attention mechanisms derived from the RoFormer/Transformer architecture. The Mel scale provides a spectral representation related to human auditory perception.

This project uses **pre-trained weights** for inference. The model is not trained from scratch as part of this work.

## Whisper

The separated vocal track is used as input to **[Whisper](https://github.com/openai/whisper)**, an automatic speech recognition model developed by OpenAI.

Whisper is used to:

- transcribe the lyrics;
- obtain word-level timestamps;
- generate synchronization information;
- produce `.srt` subtitle files.

The **Whisper large-v3** model is used in this project.

## Generated files

The source separation stage produces two main files:

```text
vocals.wav
instrumental.wav
```

- `vocals.wav` — vocal track separated by Mel-Band RoFormer.
- `instrumental.wav` — instrumental track used as the audio basis for the karaoke version.

The vocal track is subsequently used for transcription, while the instrumental track is used as the audio basis for the karaoke version.

## Requirements

Requirements vary depending on the processing stage.

The project generally uses:

- Python;
- PyTorch;
- CUDA, when available, for GPU acceleration;
- Whisper;
- FFmpeg;
- dependencies required by `Music-Source-Separation-Training`.

Since the source separation and transcription stages use different dependency configurations, separate Python environments are recommended.

## Environment organization

During development, separate environments were used for source separation and transcription to avoid dependency conflicts.

A simplified representation is:

```text
Source separation environment
└── Mel-Band RoFormer
    └── PyTorch + CUDA

Transcription environment
└── Whisper
    └── Audio processing
```

## Processing pipeline reproduction

In general, the processing follows these steps:

1. Configure the source separation environment.
2. Clone `Music-Source-Separation-Training`.
3. Configure the Mel-Band RoFormer model and its pre-trained weights.
4. Run source separation.
5. Use the generated vocal track as input to Whisper.
6. Generate the synchronized `.srt` subtitle file.
7. Use the video-generation script when a visual representation of the result is required.

The specific configurations and commands used during the experiments are available in the corresponding scripts in this repository.

## About this repository

This repository was created as **supplementary material for the Bachelor's Thesis**.

Its purpose is to provide access to the code developed during the implementation, experimentation, and evaluation stages of the system, contributing to the transparency and reproducibility of the work.

---

## External projects

- **Music-Source-Separation-Training** — ZFTurbo  
  https://github.com/ZFTurbo/Music-Source-Separation-Training

- **Whisper** — OpenAI  
  https://github.com/openai/whisper
