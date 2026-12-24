document.addEventListener('DOMContentLoaded', async () => {
    // 1. PythonのAPIからJSONを取得する
    const response = await fetch('/api/stats/monthly-loans');
    const result = await response.json();

    // 2. 描画先の <canvas> を取得する
    const ctx = document.getElementById('monthlyLoansChart');

   
    const data = {
        labels: result.labels,
        datasets: [{
            label: '月別貸し出し数',
            data: result.data
        }]
    };

   
    const options = {
        scales: {
            y: {
                beginAtZero: true,
                ticks: {
                    stepSize: 1 // Y軸の目盛りを整数にする
            },
            title: {
                display: true,
                text: '貸出数（冊）'
            }
        }
    },
        plugins: {
            tooltip: {
                callbacks: {
                    title: (items) => {
                        return items[0].label.replace('/','-'); // ラベルをタイトルとして表示
                    },
                    label: (context) => {
                        return `貸出数: ${context.parsed.y}冊`; // データ値をラベルとして表示
                    }
                }
            }
        }
    };

    new Chart(ctx, {
        type: 'line',
        data: data,
        options: options
    });
});
