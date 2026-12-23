# Piano del Corso di Deep Learning (da zero a esperto)

Percorso completo in **12 moduli didattici + 1 progetto finale** (13 notebook `.ipynb`), progettato per replicare fedelmente lo stile di `RIPASSO ANALISI DATI/` e allineato al codice e al framework di `Notebook_lezioni/`.

> **Convenzione sulle fonti.** Nei singoli moduli vengono citate direttamente le slide (`Lezione 1 e 2.pptx`, `Lezione 3 e 4.pptx`, `NLP.pptx`, `Training Deep Neural Networks.pdf`, `Training e Validation.pdf`) e i due testi di riferimento:
> - **UDL**: Simon J. D. Prince, *Understanding Deep Learning* (`libri DeepLearning/UnderstandingDeepLearning_02_09_26_C.pdf`, riferimento principale per teoria e parte avanzata).
> - **LBDL**: François Fleuret, *The Little Book of Deep Learning* (`libri DeepLearning/lbdl.pdf`, sintesi visiva e architetturale).
> - *Deep Learning: A Practitioner's Approach* (Patterson & Gibson) resta opzionale solo per eventuali richiami di base.

---

## 1. Specifica esatta dello stile replicabile (`RIPASSO ANALISI DATI/`)

Estratta dall'ispezione delle celle Markdown e Code (senza output) di `Modulo_01`, `Modulo_11` e `Modulo_12`.

- **Struttura e lunghezza media**:
  - Circa **36–45 celle** per notebook, bilanciate (~50% Markdown, ~50% Code).
  - Celle Markdown brevi e leggibili (media **5.6–7.5 righe**, ~500–800 caratteri).
  - Celle Code mirate e modulari (media **2.4–7.8 righe**; celle più lunghe solo per script di verifica nel progetto finale o loop di training).
- **Intestazione obbligatoria (cella 0, Markdown)**:
  - Titolo H1 con en-dash: `# Modulo X – Titolo descrittivo`.
  - Sezione `**Obiettivi del modulo**` (4–5 bullet sintetici con verbi all'infinito).
  - Sezione `**Materiale di riferimento**` con file e slide/capitoli esatti.
  - Blockquote introduttivo `> **Come leggere questo modulo.**` (o `> **Come lavorare.**` nel progetto finale) che chiarisce l'uso di callout ed esercizi nuovi.
- **Tono e formattazione in italiano**:
  - Registro diretto, chiaro e rigoroso, rivolto al lettore con il **«tu»** (*«osserva»*, *«prova»*, *«verifica»*).
  - **Nessuna emoji** in titoli, callout o testo. La gerarchia visiva usa grassetto, corsivo, blocchi di codice inline, tabelle Markdown e citazioni `>`.
  - Prima si spiega **il perché e il meccanismo** (sottosezioni `### Come funziona dentro: ...`), poi si mostra il codice.
- **Callout e tabelle ricorrenti**:
  - `> **Verifica sul corso – ...**`: riquadri che segnalano imprecisioni, refusi o differenze di versione rispetto alle slide (es. TF/Keras 2 vs 3, *shape*, iperparametri).
  - Tabelle Markdown di confronto (tipi di layer, loss/attivazioni, diagnosi overfitting/underfitting, metriche).
- **Commenti nel codice**:
  - Brevi, esplicativi e in italiano, solo dove chiariscono una scelta o un passaggio non ovvio (evitare commenti ridondanti).
- **Formato degli esercizi**:
  - Sezione `## Esercizi` suddivisa in:
    - `### Parte A – Dal corso` (tratti da slide o `Notebook_lezioni/`).
    - `### Parte B – Esercizi nuovi` (esercizi applicativi inediti dichiarati come tali).
  - Ogni esercizio ha titolo in grassetto (`**Esercizio A.1 – Titolo**`), consegna puntuale e subito sotto una cella Code vuota (o cella Markdown `*La tua risposta:*` per domande aperte/previsioni).
- **Mini-quiz, soluzioni e chiusura**:
  - Sezione `## Mini-quiz` con 5–7 domande (mix tra teoria, diagnosi pratica ed eventuali domande a scelta multipla tratte dalle slide).
  - Soluzioni nascoste in un blocco espandibile HTML:
    ```html
    <details>
    <summary><b>Soluzioni (clicca per aprire)</b></summary>
    ...
    </details>
    ```
  - Sezione finale `## Per approfondire e prossimi passi` con rimandi precisi ai capitoli UDL/LBDL/doc ufficiali e titolo del modulo successivo.
- **Convenzione specifica del progetto finale (su modello `Modulo_12`)**:
  - Testo della traccia riportato integralmente in apertura.
  - Sezioni vuote con **nomi di variabile espliciti** richiesti per i test.
  - Cella di **controlli automatici non bloccanti** basata su un helper `verifica(nome, fn)` che stampa `OK`, `DA FARE`, `SBAGLIATO` o `ERRORE` senza interrompere il notebook.
  - Sezione finale `## Domande di riflessione` per l'interpretazione critica dei risultati.

---

## 2. Stack tecnico e convenzioni (`Notebook_lezioni/`)

Rilevato dall'ispezione dei 4 notebook di lezione (`gradient_descent_lezione (1).ipynb`, `NN_exercise_LEZIONE.ipynb`, `NN_transfer_learning.ipynb`, `NN_transfer_learning_LEZIONE (1).ipynb`).

- **Framework principale**: **TensorFlow / Keras** (`tensorflow` + `tf.keras`). Nessun uso di PyTorch nei materiali di lezione.
- **Librerie e import ricorrenti**:
  - `import numpy as np`
  - `import pandas as pd`
  - `import matplotlib.pyplot as plt`
  - `import tensorflow as tf`
  - *(Nei notebook di transfer learning compare anche `import keras.layers`, ma tutta la definizione dei modelli usa `tf.keras.layers`.)*
- **Riproducibilità e stile grafici**:
  - `np.random.seed(42)` e `tf.random.set_seed(42)`
  - `plt.style.use("seaborn-v0_8")` (usato in `gradient_descent_lezione (1).ipynb`)
- **Dataset e preprocessing usati a lezione**:
  - Dati sintetici via NumPy (`np.random.randn`) per Gradient Descent 2D.
  - `tf.keras.datasets.fashion_mnist.load_data()` (split manuale `X_train_full[:-5000]` / `[-5000:]`, scaling `/ 255`).
  - `tf.keras.datasets.cifar10.load_data()` (scaling `.astype("float32") / 255.`, lista `class_names` di 10 etichette).
- **Convenzioni API Keras adottate**:
  - Modelli costruiti con `tf.keras.Sequential([...])` (`Flatten`, `Dense(..., activation="relu", kernel_initializer="he_normal")`, uscita `Dense(n_classi, activation="softmax")` o `Dense(1, activation="sigmoid")`).
  - Compilazione esplicita: `.compile(loss="sparse_categorical_crossentropy" | "binary_crossentropy", optimizer=tf.keras.optimizers.SGD(learning_rate=...), metrics=["accuracy"])`.
  - Addestramento con `history = model.fit(..., epochs=..., validation_data=(X_valid, y_valid))` e valutazione con `model.evaluate(X_test, y_test)`.
  - Salvataggio/caricamento in formato nativo: `model_A.save("my_model_A.keras")` e `tf.keras.models.load_model("my_model_A.keras")`.
  - **Pattern Transfer Learning**: clonazione con `tf.keras.models.clone_model` + `set_weights`, riuso `model_A_clone.layers[:-1]`, congelamento (`layer.trainable = False`) + **ricompilazione**, training della testa, sblocco (`layer.trainable = True`) + **ricompilazione con learning rate ridotto** per fine-tuning.
  - Riferimento a `tf.keras.applications.[nomeModello]` in `NN_exercise_LEZIONE.ipynb`.
- **Nomenclatura standard delle variabili**: `X_train_full`, `y_train_full`, `X_train`, `y_train`, `X_valid`, `y_valid`, `X_test`, `y_test`, `class_names`, `model_A`, `model_B`, `model_B_on_A`, `history`.
- **Librerie accessorie opzionali** (solo dove utili come supporto leggero, sempre senza blocchi o dipendenze PyTorch/download pesanti):
  - `scikit-learn` (metriche, confusion matrix, TF-IDF/Naive Bayes in Modulo 8).
- **Progressione API TensorFlow / Keras nel corso** (affiancate a `Sequential` man mano che i moduli avanzano):
  - **`tf.GradientTape`**: introdotto in Modulo 2 per gradienti manuali e backpropagation, ripreso per training loop personalizzati (es. VAE/GAN in Modulo 11).
  - **Callbacks** (`EarlyStopping`, `ModelCheckpoint`, `ReduceLROnPlateau`): introdotti in Modulo 4 e consolidati in Moduli 5, 6 e 13.
  - **Functional API** (`tf.keras.Model(inputs, outputs)`): introdotta per blocchi residuali e architetture non lineari (Modulo 6), multi-head/multi-output (Moduli 7, 9, 11) e progetto finale.
  - **`tf.data.Dataset`**: introdotto come pipeline efficiente (`from_tensor_slices`, `batch`, `shuffle`, `prefetch`, `map`) a partire dai moduli su immagini/sequenze (Moduli 5–6) fino al Progetto finale (Modulo 13).

---

## 3. Scaletta dei 13 notebook

| # | Nome file | Focus |
|---|---|---|
| 01 | `Modulo_01_Perceptron_tensori_e_reti_shallow.ipynb` | Fondamenti, tensori TF e MLP |
| 02 | `Modulo_02_Loss_gradient_descent_e_backpropagation.ipynb` | Loss, GD/SGD e backprop |
| 03 | `Modulo_03_Funzioni_di_attivazione_ottimizzatori_e_inizializzazione.ipynb` | Attivazioni, He/Glorot, Adam |
| 04 | `Modulo_04_Validazione_overfitting_e_regolarizzazione.ipynb` | Train/Val/Test, BatchNorm, Dropout |
| 05 | `Modulo_05_Reti_convoluzionali_CNN.ipynb` | Convoluzioni, Pooling, CNN |
| 06 | `Modulo_06_Architetture_profonde_ResNet_e_Transfer_Learning.ipynb` | Skip connections, ResNet, TL |
| 07 | `Modulo_07_Object_Detection_e_YOLO.ipynb` | IoU, NMS, mAP, YOLO |
| 08 | `Modulo_08_NLP_classico_embedding_e_RNN.ipynb` | Preprocessing, TF-IDF, Embeddings, LSTM/GRU |
| 09 | `Modulo_09_Attention_e_Transformer_da_zero.ipynb` | Self-attention, Multi-head, ViT |
| 10 | `Modulo_10_LLM_fine_tuning_e_RAG.ipynb` | BERT/GPT, Fine-tuning, Quantization, RAG |
| 11 | `Modulo_11_Modelli_generativi_VAE_GAN_e_Diffusion.ipynb` | AE, VAE, GAN, Flows, Diffusion |
| 12 | `Modulo_12_GNN_Reinforcement_Learning_teoria_ed_etica.ipynb` | GNN, RL, teoria del DL, Etica AI |
| 13 | `Modulo_13_Progetto_finale_Computer_Vision_e_Deep_Learning.ipynb` | Progetto finale CIFAR-10 end-to-end |

---

### Dettaglio modulo per modulo

#### Modulo 1 – `Modulo_01_Perceptron_tensori_e_reti_shallow.ipynb`
- **Argomenti chiave**: classificazione vs regressione, supervised vs unsupervised, perceptron e limiti lineari, reti *shallow* e *deep*, teorema di approssimazione universale, notazione matriciale, tensori in TensorFlow (`tf.Tensor`, shape, dtype, operazioni vettorizzate, `tf.keras.Sequential`).
- **Riferimenti**: `Lezione 1 e 2.pptx` (S1–S5); `Training e Validation.pdf` (S3–S7); UDL cap. 1–4; LBDL cap. 1–2, 4.1–4.2, 5.1.
- **Dataset**: sintetico NumPy (es. `make_moons` / lineare) + prime prove su `tf.keras.datasets.fashion_mnist` (già leggero e built-in).
- **Esercizi pratici**: (A) implementare un perceptron logico e verificare il limite XOR; (B) manipolazione di tensori TF e confronto di parametri tra una rete shallow e una deep con `model.summary()`; verifica dei tipi e delle shape su Fashion-MNIST.

#### Modulo 2 – `Modulo_02_Loss_gradient_descent_e_backpropagation.ipynb`
- **Argomenti chiave**: massima verosimiglianza e ricetta per le loss (MSE, BCE, cross-entropy), Batch GD vs Mini-batch GD vs SGD, traiettoria dei parametri su contour 2D, forward e backward pass, chain rule e algoritmo di backpropagation, `tf.GradientTape`, problemi di vanishing/exploding gradient.
- **Riferimenti**: `Lezione 1 e 2.pptx` (S6–S11, S25–S31); `Training e Validation.pdf` (S10–S18); `gradient_descent_lezione (1).ipynb`; UDL cap. 5–7; LBDL cap. 3.1, 3.3–3.4.
- **Dataset**: sintetico lineare 2 parametri (come da `gradient_descent_lezione (1).ipynb`: `n_samples=500`, `true_w=[3.0, -2.0]`).
- **Esercizi pratici**: (A) soluzione guidata di `gradient_descent_lezione (1).ipynb` con funzione `train_gd(..., mode="batch"|"minibatch"|"sgd")`, contour plot 2D e curva della cost function; (B) verificare numericamente un gradiente manuale con `tf.GradientTape` e sperimentare learning rate troppo piccolo vs troppo grande.

#### Modulo 3 – `Modulo_03_Funzioni_di_attivazione_ottimizzatori_e_inizializzazione.ipynb`
- **Argomenti chiave**: attivazioni (Sigmoid, Tanh, ReLU, LeakyReLU, ELU, GELU, Swish, Softmax) e derivate, problema *dying ReLU*, inizializzazione Glorot (Xavier) e He, ottimizzatori (SGD, Momentum, Nesterov, AdaGrad, RMSProp, Adam) e iperparametri.
- **Riferimenti**: `Lezione 1 e 2.pptx` (S12–S24); `Training Deep Neural Networks.pdf` (S3–S10, S14, S16–S20); UDL cap. 6.3–6.5, 7.5; LBDL cap. 3.5, 4.3.
- **Dataset**: `fashion_mnist` (subset veloce da 15–20k campioni per confronti rapidi in CPU).
- **Esercizi pratici**: (A) grafici comparativi di funzioni di attivazione e relative derivate; (B) esperimento controllato di inizializzazione (costante vs He vs Glorot) osservando la distribuzione delle attivazioni per layer; (C) benchmark di convergenza SGD vs Momentum vs RMSProp vs Adam sulla stessa MLP.

#### Modulo 4 – `Modulo_04_Validazione_overfitting_e_regolarizzazione.ipynb`
- **Argomenti chiave**: split train-val-test, fonti di errore (bias/variance, noise), curve di apprendimento e diagnosi overfitting/underfitting, *double descent* (cenni), regolarizzazione esplicita (L1/L2, Dropout) e implicita (early stopping), Batch Normalization e Layer Normalization, data augmentation tabellare/immagini, scelta degli iperparametri e callback Keras (`EarlyStopping`, `ModelCheckpoint`, `ReduceLROnPlateau`).
- **Riferimenti**: `Training e Validation.pdf` (S8–S9, S19–S22); `Training Deep Neural Networks.pdf` (S11–S13); UDL cap. 8–9; LBDL cap. 1.3, 3.6, 4.5–4.6.
- **Dataset**: `fashion_mnist` (subset) + sintetico non lineare rumoroso per visualizzare il *double descent*.
- **Esercizi pratici**: (A) riprodurre overfitting intenzionale su pochi esempi e risolverlo con L2 + Dropout + EarlyStopping; (B) confrontare MLP con e senza BatchNormalization su reti profonde (8+ layer); (C) mini grid search di learning rate e dropout rate usando il validation set (senza toccare il test set).

#### Modulo 5 – `Modulo_05_Reti_convoluzionali_CNN.ipynb`
- **Argomenti chiave**: invarianza ed equivariancia alla traslazione, convoluzione 1D e 2D, kernel/filtri, stride, padding, dilation, receptive field, pooling (Max/Average/GlobalAverage), strati FC vs Flatten, architetture classiche (LeNet, AlexNet, VGG).
- **Riferimenti**: `Lezione 1 e 2.pptx` (S32–S39); `NN_exercise_LEZIONE.ipynb`; UDL cap. 10; LBDL cap. 4.2, 4.4, 5.2, 6.2.
- **Dataset**: `fashion_mnist` (veloce) e `cifar10` (subset o 10 epoche leggere).
- **Esercizi pratici**: (A) applicare filtri manuali (edge detection, blur) con `scipy`/NumPy e `tf.nn.conv2d`; (B) confrontare parametri e accuratezza di una ANN vs una CNN compatta su `fashion_mnist`/`cifar10`; (C) visualizzare le feature map apprese dal primo layer convoluzionale.

#### Modulo 6 – `Modulo_06_Architetture_profonde_ResNet_e_Transfer_Learning.ipynb`
- **Argomenti chiave**: degradazione nelle reti molto profonde, skip connections e blocchi residuali (identity vs projection), esplosione dei gradienti e BatchNorm nelle ResNet, architetture residuali comuni (ResNet, MobileNet, EfficientNet), Transfer Learning: feature extraction (layer congelati) + fine-tuning a learning rate ridotto, `tf.keras.applications`.
- **Riferimenti**: `Training Deep Neural Networks.pdf` (S15); `NN_transfer_learning.ipynb`; `NN_transfer_learning_LEZIONE (1).ipynb`; `NN_exercise_LEZIONE.ipynb`; UDL cap. 11; LBDL cap. 4.7, 5.2.
- **Dataset**: `fashion_mnist` (split A/B esatto della lezione: 8 classi + 200 campioni di T-shirt/Pullover).
- **Esercizi pratici**: (A) implementare per intero la traccia di `NN_transfer_learning_LEZIONE (1).ipynb` (modello A salvato `.keras`, modello B da zero, modello B_on_A congelato + fine-tuning); (B) costruire un blocco residuale con l'API Funzionale Keras (`layers.Add()`); (C) esempio di feature extraction con `MobileNetV2` (con gestione offline/download).

#### Modulo 7 – `Modulo_07_Object_Detection_e_YOLO.ipynb`
- **Argomenti chiave**: classificazione vs localizzazione vs detection vs segmentazione, two-stage (R-CNN, Fast/Faster R-CNN) vs one-stage (SSD, YOLO), griglia e feature map, bounding box, anchor boxes vs anchor-free, componenti della loss (box/objectness/classificazione), IoU, Non-Maximum Suppression (NMS), metriche mAP@50 e mAP@50-95, architettura Backbone/Neck/Head, formato dataset YOLO (solo concettuale/struttura).
- **Riferimenti**: `Lezione 3 e 4.pptx` (S1–S30); UDL cap. 10.4–10.5; LBDL cap. 6.3–6.4.
- **Dataset**: forme geometriche sintetiche generate via NumPy con bounding box esatti (per training leggero in locale, zero download).
- **Vincolo implementativo**: tutto implementato in **`tf.keras` puro** (Functional API multi-output, loss composita, bounding box, IoU, NMS e griglia/mini-detector), **senza** librerie PyTorch (es. `ultralytics`) né download pesanti.
- **Esercizi pratici**: (A) implementare da zero in NumPy `iou(box_a, box_b)` e `non_max_suppression(boxes, scores, iou_thr)`; (B) calcolare Precision/Recall e Average Precision (AP) su predizioni simulate; (C) addestrare un mini-detector a griglia in `tf.keras` puro (objectness + classificazione + coordinate box).

#### Modulo 8 – `Modulo_08_NLP_classico_embedding_e_RNN.ipynb`
- **Argomenti chiave**: pipeline NLP, tokenizzazione, normalizzazione, stopwords, stemming/lemmatization, regex, n-grammi, One-Hot, Bag of Words, TF-IDF, cosine similarity, Naive Bayes e metriche di classificazione (confusion matrix, precision, recall, F1), ipotesi distribuzionale, Word2Vec/GloVe e limiti/bias degli embedding statici, reti ricorrenti (SimpleRNN), vanishing gradient su sequenze, LSTM e GRU.
- **Riferimenti**: `NLP.pptx` (S1–S53); UDL cap. 12.1; LBDL cap. 4.9.
- **Dataset**: piccolo corpus di recensioni in italiano integrato nel notebook (o salvato in `CORSO_DEEP_LEARNING/dati/recensioni_demo.csv`) + `tf.keras.datasets.imdb` (builtin, `num_words=10000`, `maxlen=100`).
- **Esercizi pratici**: (A) preprocessing e confronto BoW vs TF-IDF con `cosine_similarity`; (B) baseline Naive Bayes con confusion matrix e F1; (C) classificazione sentiment su IMDB confrontando `Embedding` + `GlobalAveragePooling1D` vs `LSTM` vs `GRU` in Keras.

#### Modulo 9 – `Modulo_09_Attention_e_Transformer_da_zero.ipynb`
- **Argomenti chiave**: limiti delle RNN e parallelizzazione, query/key/value (Q, K, V), scaled dot-product attention e perché si divide per $\sqrt{d_k}$, causal masking, Multi-Head Attention, Positional Encoding (sinusoidale e appreso), struttura del blocco Transformer (Add & Norm, LayerNorm, FFN, connessioni residuali), costo quadratico e context window, cenni a Vision Transformer (ViT).
- **Riferimenti**: `NLP.pptx` (S54–S68); UDL cap. 12.2–12.5, 12.10; LBDL cap. 4.8, 4.10, 5.3.
- **Dataset**: `imdb` (subset veloce) per classificazione con Transformer encoder + frasi sintetiche brevi per ispezionare i pesi di attenzione.
- **Esercizi pratici**: (A) implementare scaled dot-product attention in NumPy passo-passo con heatmap dei pesi; (B) costruire una classe `TransformerBlock` personalizzata in `tf.keras.layers.Layer` usando `MultiHeadAttention`; (C) prototipare un mini-patchify per immagini (idea base di ViT) e verificare le dimensioni dei tensori.

#### Modulo 10 – `Modulo_10_LLM_fine_tuning_e_RAG.ipynb`
- **Argomenti chiave**: encoder-only (BERT, MLM) vs decoder-only (GPT, causal LM) vs encoder-decoder (T5), modelli autoregressivi, scaling laws e addestramento su larga scala, paradigma pre-training + fine-tuning, prompting (zero-shot, few-shot, chain-of-thought), **RAG** (chunking, embedding, retrieval per cosine similarity), quantization, adapter/LoRA e model merging (concetti + mini-implementazione didattica).
- **Riferimenti**: `NLP.pptx` (S69–S82); UDL cap. 12.6–12.9; LBDL cap. 3.2, 3.7–3.8, 7.1, 8.1–8.4.
- **Dataset**: piccoli testi/knowledge base didattica in italiano salvati in `CORSO_DEEP_LEARNING/dati/` (es. `kb_dl.json`) per RAG e mini-training 100% locale.
- **Vincolo implementativo**: **tutto leggero e 100% eseguibile in locale senza API key né modelli da GB** (mini adapter/LoRA e fine-tuning su modello `tf.keras` compatto + pipeline RAG costruita da zero con similarity su piccoli testi in `dati/`).
- **Esercizi pratici**: (A) mini-GPT character-level in Keras con causal mask e *temperature sampling*; (B) mini adapter low-rank (`tf.keras.layers.Layer`) e fine-tuning sul modello compatto; (C) pipeline RAG completa da zero (chunking, indicizzazione per similarity su `dati/`, top-k retrieval e composizione del contesto).

#### Modulo 11 – `Modulo_11_Modelli_generativi_VAE_GAN_e_Diffusion.ipynb`
- **Argomenti chiave**: tassonomia dei modelli generativi (likelihood-based vs implicit), autoencoder per denoising e riduzione dimensionale, **VAE** (variabili latenti, ELBO, KL divergence, reparameterization trick), **GAN** (generatore vs discriminatore, instabilità del training, conditional GAN, cenni StyleGAN), Normalizing Flows (cenni teorici e invertibilità), **Diffusion Models** (forward noising, reverse denoising, noise prediction loss).
- **Riferimenti**: UDL cap. 14–18; LBDL cap. 6.1, 7.2.
- **Dataset**: `fashion_mnist` / `mnist` (built-in, immagini `28×28` veloci anche su CPU).
- **Esercizi pratici**: (A) Denoising Autoencoder su `fashion_mnist` con rumore gaussiano; (B) **VAE** completo in Keras con custom `train_step`, campionamento dallo spazio latente 2D e griglia generata; (C) mini-DCGAN (o GAN densa) con monitoraggio delle loss di G e D; (D) forward diffusion schedule (α, β, $\bar{\alpha}$) e visualizzazione progressiva della corruzione/ricostruzione.

#### Modulo 12 – `Modulo_12_GNN_Reinforcement_Learning_teoria_ed_etica.ipynb`
- **Argomenti chiave** *(sezioni compatte e gestibili)*:
  - **GNN**: rappresentazione di grafi (matrice di adiacenza $A$, degree $D$, features $X$), node classification, layer GCN (message passing).
  - **Reinforcement Learning**: MDP, reward, return scontato, policy, Q-learning tabellare e DQN essenziale.
  - **Perché il DL funziona**: paesaggio della loss, generalizzazione oltre l'interpolazione, sovraparametrizzazione e ruolo della profondità.
  - **Etica dell'AI**: value alignment, bias nei dati e nei modelli, misuse intenzionale, AI responsabile e audit minimo.
- **Riferimenti**: UDL cap. 13, 19–21; LBDL cap. 6.7; `NLP.pptx` (S79).
- **Dataset**: mini-grafo sintetico (NumPy, zero download) + mini-ambiente `GridWorld` in Python puro (nessuna dipendenza `gymnasium`).
- **Vincolo implementativo**: mantenere ogni sezione compatta con una **mini demo eseguibile** per GNN e una per RL, così il notebook resta rapido e gestibile.
- **Esercizi pratici**: (A) mini demo GCN ($D^{-1/2} \tilde{A} D^{-1/2} X W$) in TensorFlow/NumPy su node classification; (B) mini demo Q-learning / piccola Q-network su `GridWorld`; (C) checklist guidata di analisi etica (bias/privacy/rischi) su un caso d'uso reale di DL.

#### Modulo 13 – `Modulo_13_Progetto_finale_Computer_Vision_e_Deep_Learning.ipynb`
- **Argomenti chiave**: integrazione end-to-end del percorso core (`NN_exercise_LEZIONE.ipynb`): esplorazione dati e controllo qualità, pipeline **`tf.data.Dataset`**, split train-val-test senza leakage, **callbacks** (`EarlyStopping`, `ModelCheckpoint`, `ReduceLROnPlateau`), training e valutazione comparativa su CIFAR-10 tra:
  1. **Baseline ANN (MLP)** con regolarizzazione;
  2. **CNN custom** (Functional API, BatchNorm, Dropout e data augmentation);
  3. **Modello avanzato** (Transfer Learning / blocco ResNet con `tf.keras.applications`, fase frozen + fine-tuning a lr ridotto).
  - **Grad-CAM ed error analysis** (heatmap sulle predizioni corrette/errate e casi più difficili), **confusion matrix** (con Precision/Recall/F1 per classe), curve di training, tabella di confronto finale e **salvataggio/ricaricamento in formato `.keras`**.
- **Riferimenti**: `NN_exercise_LEZIONE.ipynb`; `NN_transfer_learning.ipynb`; sintesi dei Moduli 1–6 (con estensioni opzionali verso Moduli 7 e 10).
- **Dataset**: `tf.keras.datasets.cifar10.load_data()` (caricamento automatico, con opzione subset CPU-friendly tramite `tf.data`).
- **Esercizi / Struttura di verifica**:
  - Sezioni numerate con nomi di variabili obbligatori (`X_train`, `X_valid`, `X_test`, `model_ann`, `model_cnn`, `model_tl`, `risultati_modelli`, ecc.).
  - Cella finale di **controlli automatici non bloccanti** (`verifica(...)` su shape, assenza NaN, normalizzazione `[0, 1]`, presenza dei modelli, confusion matrix, salvataggio/ricaricamento `.keras` e integrità tabella finale).
  - Sezione `## Domande di riflessione` (trade-off accuratezza/parametri/tempo, lettura Grad-CAM, dove sbaglia la CNN, limiti del dataset e rischi di deployment).

---

## 4. Note per la generazione dei notebook (prossimi passi)

- I dataset di grandi dimensioni **non** vanno scaricati o salvati manualmente in `CORSO_DEEP_LEARNING/dati/`: i moduli usano dataset built-in di `tf.keras.datasets` o generatori NumPy riproducibili; `CORSO_DEEP_LEARNING/dati/` ospiterà solo piccoli file CSV/JSON di supporto (es. `recensioni_demo.csv`, `kb_dl.json`) creati direttamente se necessari.
- Ogni notebook dovrà essere eseguito/pensato per funzionare anche su **CPU standard** (con parametri `epochs` e `subset` ragionevoli e un flag `FAST_MODE = True` opzionale dove utile).
- **Nessun `.ipynb` viene generato in questa fase**: questo file è la specifica unica di riferimento prima di iniziare la creazione dei singoli notebook.
