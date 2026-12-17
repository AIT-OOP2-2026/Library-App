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

   
    const options = {};

    new Chart(ctx, {
        type: 'line',
        data: data,
        options: options
    });
});
